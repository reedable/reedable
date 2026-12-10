---
name: close-story
description: Close a delivered story in the project's stories repository after it meets the project's closure requirements.
---

# Close Story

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
3. Close the story using the procedure in the story guide. Publish and verify
   the change in the stories repository.
4. After verifying closure, remove the story's linked worktree and delete its
   local implementation branch. Confirm the worktree is clean, including
   untracked files, and all work on the branch was delivered. Use
   `git worktree remove` and `git branch -d` without force. If either refuses,
   preserve the affected worktree or branch and report what remains.
5. Report the closure and cleanup status and link to the implementation PRs.

If a required GPG key is locked or GitHub access is unavailable, pause the
blocked operation and ask the user for the help needed to resume. Reuse
completed steps after verifying their state.
