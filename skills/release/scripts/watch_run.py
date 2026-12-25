#!/usr/bin/env python3
"""Watch a GitHub Actions run, resubmitting jobs that no runner picked up.

Exit status: 0 the run succeeded, 1 it failed for another reason, 2 the
resubmission limit was reached, 3 GitHub could not be read or written.
"""

import argparse
import json
import subprocess
import sys
import time

# GitHub's annotation on a job that no hosted runner accepted. Its capacity
# notice also appears on jobs that did run, so it is not evidence by itself.
NO_RUNNER = "was not acquired by Runner"
PASSED = ("success", "skipped")


class GitHubError(Exception):
    pass


def gh(*args):
    result = subprocess.run(["gh", *args], capture_output=True, text=True)
    if result.returncode:
        raise GitHubError(result.stderr.strip() or f"gh {args[0]} failed")
    return result.stdout


def read_run(repo, run):
    fields = "status,conclusion,attempt,jobs,url"
    return json.loads(gh("run", "view", run, "--repo", repo, "--json", fields))


def annotations(repo, job):
    path = f"repos/{repo}/check-runs/{job}/annotations"
    return gh("api", "--paginate", path, "--jq", ".[].message")


def classify(repo, jobs, gates):
    """Split the unsuccessful jobs into runner shortages and other failures."""
    shortages, others = [], []
    for job in jobs:
        if job["conclusion"] in PASSED:
            continue
        messages = annotations(repo, job["databaseId"])
        if NO_RUNNER in messages:
            shortages.append(job["name"])
        else:
            others.append((job["name"], messages.strip()))
    # A gate job only repeats the result of the jobs it waits for.
    if shortages:
        others = [other for other in others if other[0] not in gates]
    return shortages, others


def say(message):
    print(f"{time.strftime('%H:%M:%S')} {message}", flush=True)


def watch(options):
    reruns = 0
    resubmitted = 0  # the attempt most recently resubmitted
    errors = 0
    while True:
        try:
            run = read_run(options.repo, options.run)
            if run["status"] == "completed" and run["attempt"] > resubmitted:
                if run["conclusion"] == "success":
                    say(f"Succeeded on attempt {run['attempt']} after "
                        f"{reruns} resubmissions: {run['url']}")
                    return 0
                shortages, others = classify(options.repo, run["jobs"], options.gate)
                if others or not shortages:
                    say(f"Stopped: {run['conclusion']} on attempt "
                        f"{run['attempt']}: {run['url']}")
                    for name, messages in others:
                        print(f"- {name}: {messages or 'no annotation'}", flush=True)
                    return 1
                if reruns >= options.max_reruns:
                    say(f"Stopped: still no runner after {reruns} resubmissions: "
                        f"{run['url']}")
                    return 2
                gh("run", "rerun", options.run, "--repo", options.repo, "--failed")
                reruns += 1
                resubmitted = run["attempt"]
                say(f"Resubmission {reruns}: no runner for {', '.join(shortages)}")
            errors = 0
        except GitHubError as error:
            errors += 1
            if errors >= options.max_errors:
                say(f"Stopped: GitHub is unavailable: {error}")
                return 3
        time.sleep(options.interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--repo", required=True, help="OWNER/REPOSITORY")
    parser.add_argument("--run", required=True, help="workflow run ID")
    parser.add_argument("--gate", action="append", default=[],
                        help="name of a job that only aggregates other jobs")
    parser.add_argument("--max-reruns", type=int, default=10)
    parser.add_argument("--max-errors", type=int, default=30)
    parser.add_argument("--interval", type=float, default=60)
    return watch(parser.parse_args())


if __name__ == "__main__":
    sys.exit(main())
