import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

# Stands in for gh: replays the listed runs, one per `run view`.
FAKE_GH = """#!{python}
import json, os, sys
from pathlib import Path

root = Path(os.environ["FAKE_GH"])
state = json.loads((root / "state.json").read_text())
args = sys.argv[1:]
status = 0
if args[:2] == ["run", "view"]:
    run = state["runs"].pop(0) if len(state["runs"]) > 1 else state["runs"][0]
    if run is None:
        status = 1
    else:
        print(json.dumps(run))
elif args[:2] == ["run", "rerun"]:
    state["reruns"].append(args)
elif args[0] == "api":
    job = args[2].split("/")[-2]
    print(state["annotations"].get(job, ""))
(root / "state.json").write_text(json.dumps(state))
sys.exit(status)
"""

NO_RUNNER = "The job was not acquired by Runner of type hosted"


def run(attempt, conclusion="", **jobs):
    return {
        "status": "completed" if conclusion else "in_progress",
        "conclusion": conclusion,
        "attempt": attempt,
        "url": "https://example.invalid/run",
        "jobs": [
            {"databaseId": name, "name": name, "conclusion": result}
            for name, result in jobs.items()
        ],
    }


class WatchRunTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        fake = self.root / "gh"
        fake.write_text(FAKE_GH.format(python=sys.executable))
        fake.chmod(0o755)

    def watch(self, runs, annotations=None, *args):
        state = self.root / "state.json"
        state.write_text(json.dumps(
            {"runs": runs, "annotations": annotations or {}, "reruns": []}
        ))
        result = subprocess.run(
            [sys.executable, Path(__file__).with_name("watch_run.py"),
             "--repo", "o/r", "--run", "1", "--interval", "0", *args],
            env={**os.environ, "FAKE_GH": str(self.root),
                 "PATH": f"{self.root}{os.pathsep}{os.environ['PATH']}"},
            capture_output=True, text=True, timeout=30,
        )
        reruns = json.loads(state.read_text())["reruns"]
        return result.returncode, result.stdout, len(reruns)

    def test_success_needs_no_resubmission(self):
        status, _, reruns = self.watch([run(1), run(1, "success")])
        self.assertEqual((status, reruns), (0, 0))

    def test_resubmits_every_shortage_once_per_attempt(self):
        failed = run(1, "failure", a="cancelled", b="cancelled", c="success")
        status, output, reruns = self.watch(
            # The finished attempt is still reported just after resubmission.
            [failed, failed, run(2), run(2, "success")],
            {"a": NO_RUNNER, "b": NO_RUNNER},
        )
        self.assertEqual((status, reruns), (0, 1), output)

    def test_stops_when_any_job_failed_for_another_reason(self):
        status, output, reruns = self.watch(
            [run(1, "failure", a="cancelled", b="failure")],
            {"a": NO_RUNNER, "b": "Process completed with exit code 1."},
        )
        self.assertEqual((status, reruns), (1, 0))
        self.assertIn("- b: Process completed", output)

    def test_stops_on_a_cancellation_without_the_runner_message(self):
        status, _, reruns = self.watch([run(1, "cancelled", a="cancelled")])
        self.assertEqual((status, reruns), (1, 0))

    def test_ignores_a_gate_job_only_alongside_a_shortage(self):
        status, _, reruns = self.watch(
            [run(1, "failure", a="cancelled", gate="failure"), run(2, "success")],
            {"a": NO_RUNNER}, "--gate", "gate",
        )
        self.assertEqual((status, reruns), (0, 1))
        status, _, reruns = self.watch(
            [run(1, "failure", gate="failure")], None, "--gate", "gate",
        )
        self.assertEqual((status, reruns), (1, 0))

    def test_stops_at_the_resubmission_limit(self):
        status, _, reruns = self.watch(
            [run(1, "failure", a="cancelled"), run(2, "failure", a="cancelled")],
            {"a": NO_RUNNER}, "--max-reruns", "1",
        )
        self.assertEqual((status, reruns), (2, 1))

    def test_survives_a_read_error_and_gives_up_on_a_persistent_one(self):
        status, _, _ = self.watch([None, run(1, "success")])
        self.assertEqual(status, 0)
        status, _, _ = self.watch([None], None, "--max-errors", "2")
        self.assertEqual(status, 3)


if __name__ == "__main__":
    unittest.main()
