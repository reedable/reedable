"""Exercise the delivery gate without modifying a GitHub pull request."""

from contextlib import redirect_stderr, redirect_stdout
import io
import json
import unittest
from unittest.mock import patch

import enable_auto_merge


class AutoMergeTest(unittest.TestCase):
    def setUp(self):
        self.supplied_args = [
            "enable_auto_merge.py", "--repo", "owner/repo", "--pr", "161",
            "--base", "feature/cache", "--head", "expected-head", "--method", "merge",
        ]
        self.pr = {
            "baseRefName": "feature/cache",
            "headRefOid": "expected-head",
            "state": "OPEN",
            "isDraft": False,
            "autoMergeRequest": None,
            "url": "https://github.com/owner/repo/pull/161",
        }

    def run_gate(self, *responses):
        stdout, stderr = io.StringIO(), io.StringIO()
        with (
            patch("sys.argv", self.supplied_args),
            patch.object(enable_auto_merge, "github", side_effect=responses) as github,
            redirect_stdout(stdout),
            redirect_stderr(stderr),
        ):
            code = enable_auto_merge.main()
        return code, stdout.getvalue(), stderr.getvalue(), github.call_args_list

    def test_stacked_pr_enables_and_verifies_auto_merge(self):
        enabled = {**self.pr, "autoMergeRequest": {"mergeMethod": "MERGE"}}
        code, stdout, _, calls = self.run_gate(json.dumps(self.pr), "", json.dumps(enabled))
        self.assertEqual(code, 0)
        self.assertIn("Auto-merge enabled into feature/cache", stdout)
        self.assertEqual(calls[1].args, (
            "pr", "merge", "161", "--repo", "owner/repo", "--auto",
            "--merge", "--match-head-commit", "expected-head",
        ))

    def test_immediate_merge_is_valid(self):
        merged = {**self.pr, "state": "MERGED"}
        code, stdout, _, calls = self.run_gate(json.dumps(self.pr), "", json.dumps(merged))
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 3)
        self.assertIn("Merged into feature/cache", stdout)

    def test_target_head_and_draft_are_checked_before_mutation(self):
        for change in (
            {"baseRefName": "main"},
            {"headRefOid": "new-head"},
            {"isDraft": True},
        ):
            with self.subTest(change=change):
                code, _, _, calls = self.run_gate(json.dumps({**self.pr, **change}))
                self.assertEqual(code, 1)
                self.assertEqual(len(calls), 1)

    def test_readback_must_confirm_delivery(self):
        code, _, stderr, _ = self.run_gate(json.dumps(self.pr), "", json.dumps(self.pr))
        self.assertEqual(code, 1)
        self.assertIn("did not enable auto-merge", stderr)

    def test_retarget_during_request_is_reported_as_failure(self):
        retargeted = {**self.pr, "baseRefName": "main", "state": "MERGED"}
        code, stdout, stderr, _ = self.run_gate(
            json.dumps(self.pr), "", json.dumps(retargeted)
        )
        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn("Expected base feature/cache, found main", stderr)

    def test_already_enabled_pr_does_not_mutate(self):
        enabled = {**self.pr, "autoMergeRequest": {"mergeMethod": "MERGE"}}
        code, _, _, calls = self.run_gate(json.dumps(enabled))
        self.assertEqual(code, 0)
        self.assertEqual(len(calls), 1)


if __name__ == "__main__":
    unittest.main()
