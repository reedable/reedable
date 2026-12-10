---
name: verify-implementation
description: Verify an active development story against its acceptance criteria and project completion requirements. Use to check readiness to close or prepare a verification handoff.
---

# Verify Implementation

Before following this skill, read and follow the [Assistant role](../../../../docs/assistant-role.md).

1. Identify the active story and every implementation worktree it affects. Use
   the branch naming rules in the applicable project workflow and the
   checked-out branches to confirm the match. Apply shared story naming
   conventions only where the project adopts them. If the workflow, story, or
   implementation scope is unclear, ask the user and wait before proceeding.
2. Read the story, project instructions, and
   [shared verification guidance](../../../../docs/development/verification.md).
   Map the acceptance criteria to evidence and choose the project's checks
   for the final changes.
3. Run the checks available in the current environment. Record the commit and
   any uncommitted changes covered by the results. If a later edit affects a
   check, rerun it before treating the story as ready to close.
4. Report which criteria and checks passed, failed, or remain outstanding. A
   required failure or missing result keeps the story active. For checks that
   need another environment, follow the project's handoff procedure and the
   [shared verification handoff](../../../../docs/development/story-workflow.md#verification-handoff)
   where the project adopts it. Follow its authorization, signing, and
   publishing rules. Pause and ask the
   human operator if a required GPG key is locked or required GitHub access
   is unavailable.

Report the verification outcome without closing the story.
