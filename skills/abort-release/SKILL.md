---
name: abort-release
description: Abandon a release version that will not be published, such as when testing a built release candidate finds a critical problem, and move the project on to the next version. Use when asked to abort, abandon, scrap, or withdraw a release or release candidate.
---

# Abort release

Before following this skill, read and follow the [Assistant role](../../docs/assistant-role.md).

Aborting gives up on a version. It is for a release that the user rejects, often
after its workflows succeeded. For a run that failed and can be retried, use
[release](../release/SKILL.md) instead.

Read the project's release documentation first, including how it abandons a
candidate and when a change requires a minor or major version. Where it differs
from this skill, follow it.

1. Identify the version being abandoned. Confirm the next version with the user
   unless they named it or the project's rules determine it.
2. Take stock of that version without changing anything:
   - its tags and releases, noting which releases are drafts
   - its release branch and temporary branches
   - runs that are queued or in progress
   - its pull requests, both open and merged, including the version bump
   - the version on the default branch
3. If the final version has been published, stop. A published release cannot be
   aborted, and fixing it takes a new version. Published release candidates
   stay as they are.
4. Find changes on the release branch that the default branch lacks, ignoring
   version number commits. List any that are worth keeping.
5. Show the user what you found and what you propose to cancel, close, change,
   and delete. Wait for approval. Approval covers only the listed items.
6. Carry out the approved plan in this order:
   1. Cancel the version's queued and running workflows, so they publish nothing
      more.
   2. Bring the changes worth keeping to the default branch through a pull
      request.
   3. Close the version's open release and version bump pull requests.
   4. Move the default branch to the next version with the project's version
      bump workflow, and deliver that pull request. Where the workflow rejects
      the current version, such as a release candidate on the default branch,
      follow the project's manual steps.
   5. Delete the version's draft releases, release branch, and leftover
      temporary branches. Do this last, after step 2 has preserved the changes.
7. Never delete or move a release tag, and never change a published release.
   The tags record what was built and tested.
8. Verify that the default branch carries the next version, no release branch
   or open pull request for the abandoned version remains, and the tags are
   unchanged. Report the result and anything left for the user.

The request to abort authorizes delivering the pull requests in the approved
plan. Follow [raise-pr](../implementation/steps/raise-pr/SKILL.md) and
[monitor-pr](../implementation/steps/monitor-pr/SKILL.md) for them. The fix for
the problem that caused the abort is separate work; do not start it here.
