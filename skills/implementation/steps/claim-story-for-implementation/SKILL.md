---
name: claim-story-for-implementation
description: Claim a development story and prepare its branch-named Git worktrees. Use for story setup before implementation.
---

# Claim Story for Implementation

Before following this skill, read and follow the [Assistant role](../../../../docs/assistant-role.md).

Keep the shared stories checkout on `main`. Resolve the implementation layout
for each repository from the project instructions and its Git worktree list.
Read and follow the [Git worktree conventions](../../../../docs/git/git-worktrees.md).

1. Read the project instructions in the stories repository. Before selecting
   or claiming a story, run `git pull --ff-only origin main` from that
   repository's `main` checkout. When asked to pick a story, follow the project's priority
   and readiness rules and exclude stories in `spike/` or
   legacy files named `spike__*.md`. If the user explicitly selects a spike, use
   it. If there is no eligible story to pick or the user has neither selected a story nor asked
   you to choose, ask which story to start. Identify the implementation
   repositories from the story and project instructions. Read `CONTRIBUTING.md`
   in each affected repository, including the stories repository, for the
   branching guidance that applies to that repository. Read each affected
   repository's applicable workflow and determine the exact implementation
   branch and base ref before claiming the story. Apply shared story naming
   conventions only where the project adopts them. If the workflow, repository
   mapping, branch name, or base ref cannot be determined, or the instructions
   conflict, ask the user to resolve the uncertainty and wait before claiming
   the story or creating any branch or worktree.
2. Claim the story before creating any implementation branch or worktree.
   In `<project>-stories/`, move the story, with everything in its directory, from available
   or ready to active using the project's documented mechanism, preserving the
   category path. Complete any
   required commit and push, then verify the claim. If the story is already active, verify
   that the claim belongs to this work before resuming. When the user names an active
   story to implement, the claim belongs to this work. Do not ask about it. Reuse its
   branch and worktree as step 3 describes. If the claim push is
   rejected because the remote advanced, check whether the story is still
   eligible on the remote. If it is, reconcile the claim with the latest
   changes and retry. If someone else claimed it, back out your local claim
   and report the conflict. If the claim cannot be verified, stop setup and
   report the blocker.

   If a required commit must be GPG-signed and the signing key is locked,
   pause the operation. Ask the human operator to unlock the key and wait
   for confirmation before retrying the signed commit. Keep signing enabled
   and create implementation branches or worktrees only after verifying the
   claim.

3. Use the branch name resolved in step 1. Preserve existing names for
   claimed legacy stories when the project workflow requires it. Before
   creating a new implementation branch, run a fast-forward-only pull from
   the checkout for the base branch resolved in step 1. For `origin/main`, run
   `git pull --ff-only origin main` from the `main` checkout. If the pull fails,
   preserve local work and report the blocker before creating the branch.
   Create the linked worktree from the refreshed upstream base ref. If the
   branch or path already exists, inspect it and reuse it only if it matches
   the intended repository and branch. Preserve existing work.
4. Verify each worktree's repository, branch, and path. Set the implementation
   session title to the exact branch name. If the session cannot be renamed
   from the current interface, report the exact title to use. Report the
   selected story, verified claim status, and the implementation paths.
5. If the story has [test scripts](../../../../docs/development/story-workflow.md#story-tests)
   that are not in the implementation worktree yet, copy each one to the place the
   story names. Leave the originals in the story unchanged. Fit the copies to the
   current code. Change only how a test reaches the code, such as names, paths, and
   setup, not what it proves. Run them, and report which pass and which fail. If a
   test of new behavior already passes, a protection test fails, or a test cannot be
   fitted without changing what it proves, stop and tell the user. Otherwise, commit
   the tests on their own before implementation starts.
6. If this run created an implementation branch, use
   [open-in-vscode-workspace](../../../open-in-vscode-workspace/SKILL.md) for
   each new branch name after step 4 verifies its worktrees, passing
   `--no-open` so VS Code is not launched or focused. Pass `--story` when the
   story file exists. Report each workspace file path and that it was not
   opened. If the workspace file cannot be created, report the failure and
   continue. Open a workspace only when the user asks.
