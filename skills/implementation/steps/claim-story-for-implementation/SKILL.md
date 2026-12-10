---
name: claim-story-for-implementation
description: Claim a development story and prepare its branch-named Git worktrees. Use for story setup before implementation.
---

# Claim Story for Implementation

Keep the shared stories checkout on `main`. Resolve the implementation layout
for each repository from the project instructions and its Git worktree list.
Use the existing layout so new story worktrees live alongside their peers.

- For a bare repository at `<repo>/.git` with linked worktrees under `<repo>/`,
  create the story worktree at `<repo>/<branch>/`. Use the bare repository for
  shared Git operations and the linked main checkout for main-branch edits.
- For a regular repository at `<repo>/` with sibling worktrees, create the
  story worktree at `<repo>-worktree/<branch>/`.

1. Read the project instructions in `<project>-stories/` and use the selected
   Markdown story. When asked to pick a story, follow the project's priority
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
   that the claim belongs to this work before resuming. Resolve concurrent
   claims under the project's procedure. If the claim cannot be verified,
   stop setup and report the blocker.

   If a required commit must be GPG-signed and the signing key is locked,
   pause the operation. Ask the human operator to unlock the key and wait
   for confirmation before retrying the signed commit. Keep signing enabled
   and create implementation branches or worktrees only after verifying the
   claim.
3. Derive the branch name using the story guide. For
   `active/<category>/<slug>.md`, use `<category>/<slug>` and preserve the slash
   in the worktree path. For already claimed legacy stories, keep their
   existing branch names. In each affected repository, create a linked
   worktree from the project's documented base ref. If the branch or path already
   exists, inspect it and reuse it only if it matches the intended repository
   and branch. Preserve existing work.
4. Verify each worktree's repository, branch, and path. Set the implementation
   session title to the exact branch name. If the session cannot be renamed
   from the current interface, report the exact title to use. Report the
   selected story, verified claim status, and the implementation paths.
