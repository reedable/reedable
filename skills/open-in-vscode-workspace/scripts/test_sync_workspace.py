import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class SyncWorkspaceTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve() / "Development"
        self.repository = self.root / "project"
        self.repository.mkdir(parents=True)
        self.branch = "feature/example"
        subprocess.run(
            ["git", "init", "--quiet", "--initial-branch", self.branch, self.repository],
            check=True,
        )

    def sync(self, *args):
        subprocess.run(
            [
                sys.executable,
                Path(__file__).with_name("sync_workspace.py"),
                "--root", self.root,
                "--branch", self.branch,
                "--no-open",
                *args,
            ],
            check=True,
            capture_output=True,
            text=True,
        )

    def assert_folder_order(self, workspace, content):
        folders = content["folders"]
        self.assertEqual(
            [(workspace.parent / folder["path"]).resolve() for folder in folders],
            [self.root / ".workspace", self.repository],
        )

    def test_default_workspace_starts_with_shared_directory(self):
        self.sync()
        workspace = self.root / ".workspace" / f"{self.branch}.code-workspace"
        self.assert_folder_order(workspace, json.loads(workspace.read_text()))

    def test_resync_custom_workspace_creates_shared_directory_and_preserves_settings(self):
        workspace = self.root.parent / "custom.code-workspace"
        workspace.write_text(
            '{"folders":[{"path":"Development"}],"settings":{"editor.tabSize":4}}'
        )
        self.sync("--workspace", workspace)
        updated = workspace.read_text()
        content = json.loads(updated)
        self.assert_folder_order(workspace, content)
        self.assertTrue((self.root / ".workspace").is_dir())
        self.assertEqual(content["settings"], {"editor.tabSize": 4})
        self.sync("--workspace", workspace)
        self.assertEqual(workspace.read_text(), updated)


if __name__ == "__main__":
    unittest.main()
