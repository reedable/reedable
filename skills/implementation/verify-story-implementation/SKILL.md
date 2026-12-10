---
name: verify-story-implementation
description: Verify an active development story against its acceptance criteria and project completion requirements. Use to check readiness to close or prepare a verification handoff.
---

# Verify Story Implementation

1. Identify the active story and every implementation worktree it affects. Use
   the branch naming rule in the story guide and the checked-out branches to confirm
   the match. For a story at `active/<category>/<slug>.md`, match
   `<category>/<slug>`.
   Ask if the story or its implementation scope is ambiguous.
2. Read the story, project instructions, and applicable verification requirements.
   Map the acceptance criteria to evidence and choose the required checks for
   the final changes, including documentation and formatting checks as applicable.
3. Run the checks available in the current environment. Record the commit and
   any uncommitted changes covered by the results. If a later edit affects a
   check, rerun it before treating the story as ready to close.
4. Report which criteria and checks passed, failed, or remain outstanding. A
   required failure or missing result keeps the story active. For checks that
   need another environment, follow the project's handoff procedure. Identify
   the exact revision and where to obtain it, the environment and fixtures,
   the steps, the expected results, and the evidence to record. If the project
   requires publishing the implementation or updating the story for handoff,
   follow its authorization, signing, and publishing rules. Pause and ask the
   human operator if a required GPG key is locked or required GitHub access
   is unavailable.

Report the verification outcome without closing the story.
