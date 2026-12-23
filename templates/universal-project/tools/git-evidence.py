"""Check an explicit historical receipt against scoped Git changes, not acceptance.

Python 3.9+ and local Git; no packages or app runtime.
The receipt must describe the actual tested committed source and a verified
dependency scope. Only commit endpoints, index, worktree and nonignored
untracked paths in that scope are compared, not external data or conditions."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess


RESULTS = ('pass', 'fail', 'blocked', 'not_run')
FILE_MODES = (b'100644', b'100755')
EXIT = {'no_relevant_git_changes': 0, 'stale': 1, 'unknown': 2}


class Unknown(Exception):
    """Git relevance could not be established."""


def git(*args, cwd=None, data=None, allow_missing=False):
    env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}
    env.update(GIT_OPTIONAL_LOCKS='0', GIT_NO_LAZY_FETCH='1', GIT_TERMINAL_PROMPT='0')
    result = subprocess.run(
        ['git', '--no-replace-objects', '--literal-pathspecs', '-c', 'core.fsmonitor=false',
         '-c', f'core.hooksPath={os.devnull}', *args], cwd=cwd, env=env, input=data, capture_output=True)
    if allow_missing and result.returncode == 1 and not result.stderr:
        return None
    if result.returncode or result.stderr:
        raise Unknown(f'git_query_failed:{args[0]}')
    return result.stdout


def records(data):
    return data.split(b'\0')[:-1]


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Unknown('invalid_receipt:duplicate_key')
        result[key] = value
    return result


def load_receipt(path, report):
    try:
        receipt = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_keys)
    except (OSError, UnicodeError, ValueError):
        raise Unknown('receipt_missing_or_unreadable') from None
    if not isinstance(receipt, dict):
        raise Unknown('invalid_receipt')
    for field in ('test_id', 'actual_result', 'source_sha', 'evidence_ref', 'selection_basis'):
        value = receipt.get(field)
        if not isinstance(value, str) or not value.strip():
            raise Unknown(f'missing_or_invalid_metadata:{field}')
        if field == 'actual_result' and value not in RESULTS:
            raise Unknown(f'missing_or_invalid_metadata:{field}')
        if field != 'selection_basis':  # Keep output compact; the basis stays in the receipt.
            report[field] = value
    deps = receipt.get('dependencies')
    if not isinstance(deps, list) or not deps:
        raise Unknown('missing_dependency_mapping')
    for path in deps:
        if (not isinstance(path, str) or any(part in ('', '.', '..', '.git')
                                            for part in path.split('/'))
                or any(ord(char) < 32 or 0xD800 <= ord(char) <= 0xDFFF for char in path)
                or '\\' in path):
            raise Unknown('invalid_dependency_path')
    return sorted(set(deps))


def check(receipt_path, report):
    deps = load_receipt(receipt_path, report)
    root = Path(os.fsdecode(git('rev-parse', '--show-toplevel').removesuffix(b'\n')))

    def at_root(*args, **kwargs):
        return git(*args, cwd=root, **kwargs)

    head = at_root('rev-parse', '--verify', 'HEAD^{commit}').strip().decode('ascii')
    report['current_sha'] = head
    if at_root('rev-parse', '--is-shallow-repository') != b'false\n':
        raise Unknown('shallow_repository')
    source = report['source_sha']
    if not re.fullmatch(r'[0-9a-f]{' + str(len(head)) + '}', source):
        raise Unknown('source_sha_not_full')
    if git_commit_type(at_root, source) != b'commit\n':
        raise Unknown('source_commit_unavailable')
    if at_root('merge-base', '--is-ancestor', source, head, allow_missing=True) is None:
        raise Unknown('source_not_ancestor')

    paths = ('--', *deps)
    mapped = set()
    for entry in records(at_root('ls-tree', '-r', '-z', source, *paths)):
        info, filename = entry.split(b'\t', 1)
        if info.split(b' ', 1)[0] not in FILE_MODES:
            raise Unknown('non_regular_source_dependency')
        path = os.fsdecode(filename)
        mapped.add(path)
        mapped.update(str(parent) for parent in PurePosixPath(path).parents)
    if missing := sorted(set(deps) - mapped):
        report['unmapped_dependencies'] = missing
        raise Unknown('dependencies_not_tracked_at_source')

    indexed = []
    for entry in records(at_root('ls-files', '-v', '--stage', '-z', *paths)):
        info, filename = entry.split(b'\t', 1)
        tag, mode, _, stage = info.split()
        if tag != b'H' or stage != b'0':
            raise Unknown('dependency_index_hidden_or_conflicted')
        if mode not in FILE_MODES:
            raise Unknown('non_regular_index_dependency')
        indexed.append(filename)
    if indexed:
        # Git can consult index attributes if a worktree attributes file is absent.
        # Refuse configured clean/process filters in either source.
        for flags in ((), ('--cached',)):
            attrs = records(at_root('check-attr', *flags, '-z', '--stdin', 'filter',
                                    data=b'\0'.join(indexed) + b'\0'))
            if len(attrs) != 3 * len(indexed) or any(
                    value not in (b'unspecified', b'unset') for value in attrs[2::3]):
                raise Unknown('dependency_uses_git_filter')

    diff = ('diff', '--no-ext-diff', '--no-textconv', '--no-renames', '--name-only', '-z')
    changes = {
        'committed': at_root(*diff, '--ignore-submodules=none', source, head, *paths),
        'staged': at_root(*diff, '--ignore-submodules=none', '--cached', head, *paths),
        'unstaged': at_root(*diff, '--ignore-submodules=all', *paths),
        'untracked': at_root('ls-files', '-z', '--others', '--exclude-standard', *paths),
    }
    if at_root('rev-parse', '--verify', 'HEAD^{commit}').strip().decode('ascii') != head:
        raise Unknown('head_changed_during_check')
    report['changes'] = {kind: sorted({os.fsdecode(path) for path in records(data)})
                         for kind, data in changes.items()}
    return 'stale' if any(report['changes'].values()) else 'no_relevant_git_changes'


def git_commit_type(at_root, source):
    try:
        return at_root('cat-file', '-t', source)
    except Unknown:
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    command = commands.add_parser(
        'check', help='report Git relevance; never accept or run tests',
        description='Required JSON: test_id, actual_result (pass/fail/blocked/not_run), full '
                    'source_sha, evidence_ref, selection_basis, and dependencies (literal '
                    'repo-relative tracked file/directory paths at source). '
                    'Describe the human-verified scope and why it covers the test. '
                    'Exit 0: no relevant Git changes; 1: stale; 2: unknown. '
                    'No result waives project acceptance, required checks, or environment verification.')
    command.add_argument('receipt', type=Path)
    options = parser.parse_args()
    report = {'scope': 'git_only_not_acceptance'}
    try:
        report['status'] = check(options.receipt, report)
    except (Unknown, OSError, ValueError) as error:
        report['status'] = 'unknown'
        report['reason'] = str(error) if isinstance(error, Unknown) else 'git_check_unavailable'
    print(json.dumps(report, sort_keys=True))
    return EXIT[report['status']]


if __name__ == '__main__':
    raise SystemExit(main())
