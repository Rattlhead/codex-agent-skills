"""Run README installation and update snippets in disposable local directories."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[2]
NAMES = ("task-model-router", "subagent-manager", "task-token-retrospective",
         "agent-instructions-audit", "autonomous-decision-agent",
         "plan-agent-work", "root-cause-audit", "comprehensive-audit",
         "test-workflow", "docker-workflow")


class PackagingTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="codex-skill-packaging-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.clone = self.root / "clone"
        self.home = self.root / "home"
        self.codex_home = self.home / ".codex"
        self.target = self.home / ".agents" / "skills"
        self.backup = self.codex_home / "skill-backups"
        self.clone.mkdir()
        self.target.mkdir(parents=True)
        shutil.copytree(REPO / "skills", self.clone / "skills")
        blocks = re.findall(r"```sh\n(.*?)\n```", (REPO / "README.md").read_text(), re.S)
        self.install = next(block for block in blocks if "git clone" in block)
        self.update = next(block for block in blocks if "rsync" in block)

    def run_snippet(self, snippet, skill_root=None):
        snippet = snippet[snippet.index("(\n"):]
        env = {k: v for k, v in os.environ.items() if k not in ("HOME", "CODEX_HOME", "SKILL_ROOT")}
        env.update(HOME=str(self.home), CODEX_HOME=str(self.codex_home))
        if skill_root is not None:
            env["SKILL_ROOT"] = str(skill_root)
        # Only Git fetching is mocked; the README shell uses the disposable HOME.
        prefix = 'git() { test "$*" = "pull --ff-only"; }\n'
        return subprocess.run(["sh"], input=prefix + snippet, text=True, env=env,
                              cwd=self.clone, capture_output=True)

    def assert_success(self, process):
        self.assertEqual(process.returncode, 0, process.stderr[-1500:])
        for name in NAMES:
            source = self.clone / "skills" / name
            installed = self.target / name
            expected = {p.relative_to(source): p.read_bytes()
                        for p in source.rglob("*") if p.is_file()}
            actual = {p.relative_to(installed): p.read_bytes()
                      for p in installed.rglob("*") if p.is_file()}
            self.assertEqual(actual, expected)

    def test_new_install(self):
        self.assert_success(self.run_snippet(self.install))

    def test_install_preserves_existing_directory(self):
        for name in NAMES:
            with self.subTest(name=name):
                existing = self.target / name
                existing.mkdir()
                (existing / "local.txt").write_text("keep")
                self.assertNotEqual(self.run_snippet(self.install).returncode, 0)
                self.assertEqual((existing / "local.txt").read_text(), "keep")
                self.assertEqual({p.name for p in self.target.iterdir()}, {name})
                shutil.rmtree(existing)

    def test_install_rejects_dangling_link(self):
        link = self.target / NAMES[-1]
        link.symlink_to(self.root / "absent")
        self.assertNotEqual(self.run_snippet(self.install).returncode, 0)
        self.assertTrue(link.is_symlink())
        self.assertFalse((self.target / NAMES[0]).exists())

    def test_update_backs_up_before_replacing_local_content(self):
        existing = self.target / NAMES[0]
        existing.mkdir()
        (existing / "SKILL.md").write_text("local version")
        (existing / "stale.txt").write_text("old")
        self.assert_success(self.run_snippet(self.update))
        backups = list(self.backup.iterdir())
        self.assertEqual(len(backups), 1)
        saved = backups[0] / NAMES[0]
        self.assertEqual((saved / "SKILL.md").read_text(), "local version")
        self.assertEqual((saved / "stale.txt").read_text(), "old")
        self.assertFalse((existing / "stale.txt").exists())
        run_backup = backups[0]
        self.assertTrue((run_backup / "backup-complete").is_file())
        self.assertEqual((run_backup / "existing").read_text().splitlines(), [NAMES[0]])
        created = set((run_backup / "created").read_text().splitlines())
        self.assertEqual(created, set(NAMES) - {NAMES[0]})
        # Execute the documented exact-target recovery after its dry-run.
        rollback = next(block for block in re.findall(r"```sh\n(.*?)\n```", (REPO / "README.md").read_text(), re.S)
                        if "rsync -an" in block)
        rollback = rollback.replace("/absolute/path/to/skills", str(self.target))
        rollback = rollback.replace("/absolute/path/to/skill-backups/run", str(run_backup))
        self.assertEqual(subprocess.run(["sh"], input=rollback, text=True,
                                        capture_output=True).returncode, 0)
        self.assertEqual(subprocess.run(["sh"], input=rollback.replace("rsync -an", "rsync -a"),
                                        text=True, capture_output=True).returncode, 0)
        self.assertEqual({p.name: p.read_text() for p in existing.iterdir()},
                         {"SKILL.md": "local version", "stale.txt": "old"})
        # All created paths belong to this isolated run, and remain identical to source.
        for name in created:
            target = self.target / name
            source = self.clone / "skills" / name
            self.assertEqual({p.relative_to(target): p.read_bytes() for p in target.rglob("*") if p.is_file()},
                             {p.relative_to(source): p.read_bytes() for p in source.rglob("*") if p.is_file()})
            shutil.rmtree(target)
        self.assertEqual(set(p.name for p in self.target.iterdir()), {NAMES[0]})

    def test_relative_skill_root_rejected(self):
        for snippet in (self.install, self.update):
            self.assertNotEqual(self.run_snippet(snippet, "relative").returncode, 0)
            self.assertFalse((self.clone / "relative").exists())
            self.assertFalse(self.backup.exists())
            self.assertEqual(list(self.target.iterdir()), [])

    def test_update_rejects_symbolic_link_before_any_backup(self):
        link = self.target / NAMES[-1]
        link.symlink_to(self.root / "absent")
        self.assertNotEqual(self.run_snippet(self.update).returncode, 0)
        self.assertTrue(link.is_symlink())
        self.assertFalse(self.backup.exists())

    def test_duplicate_other_scope_stops_install_and_update(self):
        existing = self.codex_home / "skills" / NAMES[-1]
        existing.mkdir(parents=True)
        (existing / "local.txt").write_text("keep")
        for snippet in (self.install, self.update):
            with self.subTest(snippet=snippet[:30]):
                self.assertNotEqual(self.run_snippet(snippet).returncode, 0)
                self.assertEqual((existing / "local.txt").read_text(), "keep")
                self.assertFalse(self.backup.exists())
                self.assertEqual(list(self.target.iterdir()), [])

    def test_explicit_legacy_scope_install(self):
        self.target = self.codex_home / "skills"
        self.assert_success(self.run_snippet(self.install, self.target))
        self.assertEqual(list((self.home / ".agents" / "skills").iterdir()), [])

    def test_install_missing_source_stops_before_writes(self):
        source = self.clone / "skills" / NAMES[-1] / "SKILL.md"
        source.unlink()
        self.assertNotEqual(self.run_snippet(self.install).returncode, 0)
        self.assertEqual(list(self.target.iterdir()), [])

    def test_update_missing_source_stops_before_writes(self):
        for name in NAMES:
            with self.subTest(name=name):
                source = self.clone / "skills" / name / "SKILL.md"
                contents = source.read_bytes()
                source.unlink()
                self.assertNotEqual(self.run_snippet(self.update).returncode, 0)
                self.assertFalse(self.backup.exists())
                self.assertEqual(list(self.target.iterdir()), [])
                source.write_bytes(contents)


if __name__ == "__main__":
    unittest.main()
