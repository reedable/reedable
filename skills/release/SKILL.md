---
name: release
description: Run a project's Release Candidate and Release workflows, watch them to completion while resubmitting jobs that had no runner, and finish the pull requests they open. Use when asked to start an RC or a release, to monitor a release run, or to finish up after one.
---

# Release

Before following this skill, read and follow the [Assistant role](../../docs/assistant-role.md).

The project's release documentation and workflow files decide which branch each
workflow may run on, how versions advance, and how failures are recovered. Read
them first. Where they differ from this skill, follow them.

## What a request authorizes

| Request | Authorizes |
| --- | --- |
| RC | Dispatching the Release Candidate workflow and watching its run |
| Release | Dispatching the Release workflow and watching its run |
| RC, then Release | Both, in that order |
| Monitor a run | Watching it and resubmitting its failed jobs |
| Finish | Delivering the pull requests the workflows opened |

Watching a run includes resubmitting jobs that had no runner. Publishing a
draft release is always the user's action.

## Choose the branch

A release branch counts only when it carries a release candidate version. Read
the version on each remote release branch, because branches of finished
releases can remain.

| Workflow | No candidate branch | One | Several |
| --- | --- | --- | --- |
| Release Candidate | Run on the default branch | Run on it | Ask |
| Release | Ask | Run on it | Ask |

Before dispatching, compare the versions on the default branch and the release
branch with the project's rules. If the rules call the state inconsistent or
the run invalid, stop and explain.

For "RC, then Release", run Release on the branch that the candidate published,
after the candidate succeeds. Stop if it does not.

## Dispatch

1. Check whether a run of the workflow is already queued or in progress for the
   branch. Watch that run instead of starting another, and say so.
2. Note the newest run ID, dispatch with `gh workflow run WORKFLOW --ref BRANCH`,
   and find the new run with
   `gh run list --workflow WORKFLOW --branch BRANCH --event workflow_dispatch`.

## Watch

Run the bundled Python 3 script in the background, so that the user can keep
working:

```sh
python3 /path/to/release/scripts/watch_run.py --repo OWNER/REPOSITORY --run RUN_ID
```

It resubmits with `gh run rerun --failed`, which keeps the jobs that passed, up
to 10 times. Pass `--gate NAME` for each job that only aggregates the results of
others. Its exit status says what happened:

- **0:** the run succeeded.
- **1:** a job failed for another reason. Read its log with
  `gh run view RUN_ID --log-failed`.
- **2:** there was still no runner at the limit. Ask whether to keep trying.
- **3:** GitHub could not be reached. Restart the script once it can.

Watching depends on the session and the machine staying awake. Tell the user
when the run will outlast them.

## Recover a failed run

When a job fails after starting, find the cause and follow the project's
recovery instructions.

- A failed draft upload or pull request creation is recovered by rerunning only
  the failed jobs. Never rerun all jobs: refs and artifacts may already be
  published.
- Rerun a transient failure, such as a network fault, once.
- When the source has to change, stop and report the failure. The fix goes
  through the project's usual delivery, followed by a new run.

If the user decides that the version cannot ship, use
[abort-release](../abort-release/SKILL.md).

## Finish

Deliver the pull requests the workflows opened, typically a version bump into
the default branch and the release branch back into it. Follow
[monitor-pr](../implementation/steps/monitor-pr/SKILL.md) for each, with these
additions:

- A request to finish authorizes merging them. Turn on auto-merge with the
  [raise-pr](../implementation/steps/raise-pr/SKILL.md) helper and a merge
  commit, so that tagged commits stay in the default branch's history.
- When version numbers conflict, keep the higher version in every version file
  and lockfile, so that the default branch never moves back.
- If a required check never starts, follow the project's instructions for pull
  requests opened by automation, such as closing and reopening them.
- Delete a merged release or version branch only when the user asks.

## Report

Give the run links, the outcome, how often jobs were resubmitted, and the draft
releases and pull requests that are waiting for the user.
