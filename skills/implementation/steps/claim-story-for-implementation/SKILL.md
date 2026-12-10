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
   repositories from the story and project instructions. Ask if the mapping is
   ambiguous.
2. Claim the story before creating any implementation branch or worktree.
   In `<project>-stories/`, move the story from available or ready to active
   using the project's documented mechanism, preserving the category path. Complete any
   required commit and push, then verify the claim. If the story is already active, verify
   that the claim belongs to this work before resuming. If the claim push is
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

3. Derive the branch name using the story guide. Keep the existing branch name
   for any already claimed legacy story. Before creating a new implementation
   branch, pull its project's documented base branch with a fast-forward-only
   pull from the base checkout. For `origin/main`, run
   `git pull --ff-only origin main` from the `main` checkout. If the pull fails,
   preserve local work and report the blocker before creating the branch.
   Create the linked worktree from the refreshed upstream base ref. If the
   branch or path already exists, inspect it and reuse it only if it matches
   the intended repository and branch. Preserve existing work.
4. Verify each worktree's repository, branch, and path. Set the implementation
   session title to the exact branch name. If the session cannot be renamed
   from the current interface, report the exact title to use. Report the
   selected story, verified claim status, and the implementation paths.
