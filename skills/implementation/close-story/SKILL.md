---
name: close-story
description: Close a delivered story in the project's stories repository after it meets the project's closure requirements.
---

# Close Story

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

1. Identify the active story and its delivery PRs. Confirm the project's
   closure criteria against the published changes, including merge status when
   required and any outstanding verification. If the criteria are still
   pending, report what remains and keep the story active. Monitor through
   completion when the user asks you to wait.
2. Before deleting a completed story, check whether any remaining story links
   to it as a prerequisite. Remove the resolved dependency from the
   **Sequencing** section, or replace the story link with the merged PR or
   durable documentation when the reference still helps explain the remaining
   work. Remove the section if it has no remaining content.
3. If the story has test scripts, confirm that the project's copies are merged.
   Close the story using the procedure in the story guide, deleting its whole
   directory. Publish and verify the change in the stories repository.
4. After verifying closure, fetch the project's integration branch in each
   affected repository. Confirm the local integration checkout (usually
   `main`) is clean, including untracked files, and fast-forward it to the
   fetched ref with `git merge --ff-only`. Verify the local tip matches the
   fetched tip. If the checkout is dirty or its tip cannot match the fetched
   tip by fast-forward, keep that repository's implementation worktree and
   branch and report the blocker. Continue cleanup where possible.
5. Confirm the story worktree is clean, including untracked files, and all
   work on the branch was delivered. Remove the worktree with
   `git worktree remove` and delete the local branch with `git branch -d`.
   If either refuses, preserve the affected worktree or branch and report
   what remains.
6. Once all of the story's implementation worktrees are gone, remove its
   generated VS Code workspace if it lists only those worktrees and the
   repository container, which every generated workspace lists first. Look for
   `.workspace/<full-branch-name>.code-workspace` under the shared repository
   checkout directory. Preserve workspaces that still reference an existing
   checkout or whose ownership is unclear. Remove empty branch directories
   under `.workspace/` with `rmdir`.
7. Report the closure and cleanup status and link to the implementation PRs.

If a required GPG key is locked or GitHub access is unavailable, pause the
blocked operation and ask the user for the help needed to resume. Reuse
completed steps after verifying their state.
