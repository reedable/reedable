import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class PreviewTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name).resolve()
        self.main = root / "main"
        self.develop = root / "develop"
        config = root / "gitconfig"
        config.write_text(
            "[user]\nname = Test\nemail = test@example.invalid\n"
            "[init]\ndefaultBranch = main\n[rerere]\nenabled = true\n"
        )
        self.environment = {
            **{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
            "GIT_CONFIG_GLOBAL": str(config),
            "GIT_CONFIG_NOSYSTEM": "1",
        }
        self.git(root, "init", "--bare", "origin.git")
        self.git(root, "clone", "origin.git", "main")
        self.commit(self.main, "shared", "base\n")
        self.git(self.main, "push", "origin", "main")
        self.git(self.main, "worktree", "add", "-b", "develop", self.develop)
        for name in ("a", "b"):
            self.create_branch(f"feature/{name}", "shared", f"{name}\n")
        self.create_branch("feature/c", "separate", "c\n")

    def git(self, directory, *args):
        return subprocess.run(
            ["git", "-C", directory, *args], env=self.environment,
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    def commit(self, directory, name, content):
        (directory / name).write_text(content)
        self.git(directory, "add", name)
        self.git(directory, "commit", "-m", f"Write {name}")

    def create_branch(self, branch, name, content):
        self.git(self.main, "switch", "-c", branch, "main")
        self.commit(self.main, name, content)
        self.git(self.main, "switch", "main")

    def preview(self, *args, status=0, **environment):
        result = subprocess.run(
            [sys.executable, Path(__file__).with_name("preview.py"),
             "--repository", self.main, *args],
            env={**self.environment, **environment}, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def head(self):
        return self.git(self.develop, "rev-parse", "HEAD")

    def add_with_conflict(self):
        output = self.preview("add", "feature/a", "feature/b", "feature/c", status=1)
        self.assertIn("Unresolved conflicts from feature/b", output)
        self.commit(self.develop, "shared", "a and b\n")
        self.preview("update")

    def test_update_continues_after_a_conflict(self):
        self.add_with_conflict()
        self.assertEqual((self.develop / "separate").read_text(), "c\n")
        self.assertEqual(self.preview("status").count("included"), 3)

    def test_rebuild_reuses_resolution_after_a_branch_lands(self):
        self.add_with_conflict()
        previous = self.head()
        self.git(self.main, "push", "origin", "feature/a:main")
        output = self.preview("rebuild")
        self.assertIn("Landed, untracked: feature/a", output)
        self.assertIn("Resolved from recordings: feature/b", output)
        self.assertEqual((self.develop / "shared").read_text(), "a and b\n")
        self.assertEqual(self.git(self.main, "rev-parse", "refs/preview/previous"), previous)
        self.assertNotIn("feature/a", self.preview("status"))

    def test_update_merges_new_commits(self):
        self.preview("add", "feature/c")
        self.git(self.main, "switch", "feature/c")
        self.commit(self.main, "separate", "newer\n")
        self.assertIn("commits to merge: 1", self.preview("status"))
        self.preview("update")
        self.assertEqual((self.develop / "separate").read_text(), "newer\n")

    def test_remove_rebuilds_without_the_branch(self):
        self.preview("add", "feature/a", "feature/c")
        self.preview("remove", "feature/a")
        self.assertEqual((self.develop / "shared").read_text(), "base\n")
        self.assertTrue((self.develop / "separate").exists())

    def test_rebuild_keeps_commits_that_are_on_no_other_branch(self):
        self.preview("add", "feature/c")
        self.commit(self.develop, "direct", "only here\n")
        before = self.head()
        self.assertIn("Write direct", self.preview("rebuild", status=1))
        self.preview("remove", "feature/c", status=1)
        self.assertEqual(self.head(), before)
        self.assertIn("feature/c  included", self.preview("status"))
        self.preview("rebuild", "--force")
        self.assertFalse((self.develop / "direct").exists())

    def test_rebuild_keeps_uncommitted_and_untracked_files(self):
        for name in ("shared", "untracked"):
            with self.subTest(name=name):
                path = self.develop / name
                path.write_text("draft\n")
                self.preview("rebuild", status=1)
                self.assertEqual(path.read_text(), "draft\n")
                if name == "shared":
                    self.git(self.develop, "restore", name)

    def test_rebuild_waits_for_a_pull_request_from_develop(self):
        self.preview("add", "feature/a", "feature/c")
        self.git(self.develop, "push", "origin", "develop")
        before = self.head()
        self.assertIn("pull request", self.preview("rebuild", status=1))
        self.preview("remove", "feature/a", status=1)
        self.assertEqual(self.head(), before)
        self.assertEqual(self.preview("status").count("included"), 2)
        self.git(self.main, "push", "origin", "develop:main")
        self.assertEqual(self.preview("rebuild").count("Landed"), 2)

    def test_rebuild_force_replaces_a_pushed_develop(self):
        self.preview("add", "feature/c")
        self.git(self.develop, "push", "origin", "develop")
        self.git(self.main, "branch", "-D", "feature/c")
        self.preview("rebuild", "--force")
        self.assertFalse((self.develop / "separate").exists())

    def test_rebuild_refuses_during_a_merge(self):
        self.preview("add", "feature/a", "feature/b", status=1)
        self.assertIn("merge is in progress", self.preview("rebuild", status=1))

    def test_add_rejects_branches_it_cannot_preview(self):
        self.git(self.main, "branch", "feature/empty", "main")
        for branch in ("main", "develop", "missing", "feature/empty"):
            with self.subTest(branch=branch):
                self.preview("add", branch, status=1)
        self.assertIn("No tracked branches", self.preview("status"))

    def test_uses_origin_when_there_is_no_local_branch(self):
        self.git(self.main, "push", "origin", "feature/c")
        self.git(self.main, "branch", "-D", "feature/c")
        self.preview("add", "feature/c")
        self.assertTrue((self.develop / "separate").exists())

    def test_ignores_git_directory_set_by_an_alias(self):
        self.preview("add", "feature/c", GIT_DIR=str(self.main / ".git"))
        self.assertTrue((self.develop / "separate").exists())
        self.assertFalse((self.main / "separate").exists())


if __name__ == "__main__":
    unittest.main()
