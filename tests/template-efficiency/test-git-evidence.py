"""Offline acceptance receipt checks in isolated Git repositories."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[2] / 'templates/universal-project/tools/git-evidence.py'
ENV = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
ENV.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull)


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix='git-evidence-')
        self.addCleanup(folder.cleanup)
        self.temp = Path(folder.name)
        self.repo = self.temp / 'repo'
        self.repo.mkdir()
        self.git('init', '-q')
        self.git('config', 'user.name', 'Git fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        (self.repo / '.git/info/exclude').write_text('ignored-*.txt\n')
        self.write('app/Calculation.txt')
        self.write('app2/Calculation.txt')
        self.write('tests/CalculationTest.txt')
        self.write('notes.txt')
        self.commit('root')
        self.source = self.git('rev-parse', 'HEAD')

    def git(self, *args, cwd=None):
        return subprocess.check_output(
            ['git', '-C', str(cwd or self.repo), *args], text=True, env=ENV).strip()

    def write(self, name, contents='original\n'):
        p = self.repo / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(contents)
        return p

    def commit(self, title):
        self.git('add', '-A')
        self.git('commit', '-qm', title)

    def check(self, *, status=0, cwd=None, raw=None, **fields):
        receipt = dict(test_id='CalculationTest::test_fixture', actual_result='pass',
                       source_sha=self.source, evidence_ref='fixture://report/calculation',
                       selection_basis='Test, calculator module and its source dependencies checked.',
                       dependencies=['app', 'tests/CalculationTest.txt'])
        receipt.update(fields)
        path = self.temp / 'receipt.json'
        path.write_text(json.dumps(receipt) if raw is None else raw)
        result = subprocess.run([sys.executable, str(CLI), 'check', str(path)],
                                cwd=cwd or self.repo, text=True, capture_output=True, env=ENV)
        self.assertEqual((status, ''), (result.returncode, result.stderr))
        return json.loads(result.stdout)

    def test_unrelated_commit_and_dirty_tree_do_not_change_scoped_historical_result(self):
        self.write('notes.txt', 'new documentation\n')
        self.commit('docs')
        self.write('app2/Calculation.txt', 'unrelated local\n')
        result = self.check(actual_result='fail', cwd=self.repo / 'tests')
        self.assertEqual('no_relevant_git_changes', result['status'])
        self.assertEqual(self.source, result['source_sha'])
        self.assertEqual(self.git('rev-parse', 'HEAD'), result['current_sha'])
        self.assertEqual('fail', result['actual_result'])
        self.assertEqual('git_only_not_acceptance', result['scope'])

    def test_committed_staged_unstaged_and_untracked_paths_are_reported(self):
        self.git('mv', 'app/Calculation.txt', 'app/Renamed.txt')
        self.commit('rename calculator')
        self.write('app/Staged.txt', 'index\n')
        self.git('add', 'app/Staged.txt')
        self.write('app/Staged.txt', 'worktree\n')
        self.write('app/New space.txt')
        self.write('app/ignored-private.txt')
        result = self.check(status=1, actual_result='pass')
        self.assertEqual('stale', result['status'])
        self.assertEqual('pass', result['actual_result'])  # historical only
        self.assertEqual({
            'committed': ['app/Calculation.txt', 'app/Renamed.txt'],
            'staged': ['app/Staged.txt'], 'unstaged': ['app/Staged.txt'],
            'untracked': ['app/New space.txt'],
        }, result['changes'])

    def test_staged_edit_reverted_only_in_worktree_is_still_stale(self):
        self.write('tests/CalculationTest.txt', 'different test\n')
        self.git('add', 'tests')
        self.write('tests/CalculationTest.txt')
        result = self.check(status=1)
        self.assertEqual(['tests/CalculationTest.txt'], result['changes']['staged'])
        self.assertEqual(['tests/CalculationTest.txt'], result['changes']['unstaged'])

    def test_a_new_dependency_without_mapping_at_source_is_unknown(self):
        self.write('app/New.txt')
        self.commit('new module')
        result = self.check(status=2, dependencies=['app/Calculation.txt', 'app/New.txt'])
        self.assertEqual('unknown', result['status'])
        self.assertEqual('dependencies_not_tracked_at_source', result['reason'])
        self.assertEqual(['app/New.txt'], result['unmapped_dependencies'])

    def test_missing_invalid_or_duplicate_metadata_fail_closed(self):
        cases = [
            ({'dependencies': []}, 'missing_dependency_mapping'),
            ({'selection_basis': ''}, 'missing_or_invalid_metadata:selection_basis'),
            ({'dependencies': ['../app']}, 'invalid_dependency_path'),
            ({'dependencies': ['app/*']}, 'dependencies_not_tracked_at_source'),
            ({'source_sha': self.source[:8]}, 'source_sha_not_full'),
            ({'source_sha': '0' * len(self.source)}, 'source_commit_unavailable'),
            ({'actual_result': 'probably'}, 'missing_or_invalid_metadata:actual_result'),
            ({'raw': '{"test_id":"first","test_id":"second"}'}, 'invalid_receipt:duplicate_key'),
            ({'raw': '{'}, 'receipt_missing_or_unreadable'),
        ]
        for fields, reason in cases:
            with self.subTest(fields=fields):
                self.assertEqual(reason, self.check(status=2, **fields)['reason'])

    def test_a_commit_on_a_diverged_branch_is_unknown(self):
        self.write('notes.txt', 'changes only on source branch\n')
        self.commit('peer')
        peer = self.git('rev-parse', 'HEAD')
        self.git('checkout', '--detach', self.source)
        self.write('notes.txt', 'changes only on current branch\n')
        self.commit('diverged')
        self.assertEqual('source_not_ancestor', self.check(status=2, source_sha=peer)['reason'])

    def test_shallow_clone_is_unknown_even_for_its_current_head(self):
        clone = self.temp / 'shallow'
        self.git('clone', '-q', '--depth=1', self.repo.as_uri(), str(clone))
        self.assertEqual('shallow_repository', self.check(status=2, cwd=clone)['reason'])

    def test_hidden_index_entries_are_unknown_instead_of_ignoring_local_edits(self):
        for flag in ('assume-unchanged', 'skip-worktree'):
            with self.subTest(flag=flag):
                self.git('update-index', '--' + flag, 'app/Calculation.txt')
                self.write('app/Calculation.txt', 'concealed change\n')
                self.assertEqual('dependency_index_hidden_or_conflicted',
                                 self.check(status=2)['reason'])
                self.git('update-index', '--no-' + flag, 'app/Calculation.txt')

    def test_a_mapped_symlink_cannot_establish_coverage_of_external_contents(self):
        (self.repo / 'app/ExternalLink').symlink_to(self.temp / 'external.txt')
        self.commit('fixture symlink')
        self.assertEqual('non_regular_source_dependency',
                         self.check(status=2, source_sha=self.git('rev-parse', 'HEAD'))['reason'])

    def test_a_configured_git_filter_is_not_executed(self):
        sentinel = self.temp / 'filter-ran'
        self.git('config', 'filter.fixture.clean', f'touch "{sentinel}"; cat')
        self.write('.gitattributes', 'app/*.txt filter=fixture\n')
        self.write('app/Calculation.txt', 'would pass through filter\n')
        self.assertEqual('dependency_uses_git_filter', self.check(status=2)['reason'])
        self.assertFalse(sentinel.exists())


    def test_a_filter_in_index_attributes_is_also_unknown(self):
        sentinel = self.temp / 'cached-filter-ran'
        self.write('.gitattributes', 'app/*.txt filter=fixture\n')
        self.git('add', '.gitattributes')
        self.write('.gitattributes', '')
        self.git('config', 'filter.fixture.clean', f'touch "{sentinel}"; cat')
        self.write('app/Calculation.txt', 'modified\n')
        self.assertEqual('dependency_uses_git_filter', self.check(status=2)['reason'])
        self.assertFalse(sentinel.exists())


if __name__ == '__main__':
    unittest.main()
