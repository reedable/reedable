---
name: raise-pr
description: Verify story changes, commit and push them, and open a pull request. Use when asked to push a story or open its PR.
---

# Raise PR

1. Identify the story, its implementation branches, and the project's delivery
   rules. Check that the final changes meet the acceptance criteria and required
   checks. Use [verify-story-implementation](../verify-story-implementation/SKILL.md) if evidence is missing
   or stale. Follow the project's verification handoff rules when a check needs
   another environment.
2. In each affected repository, commit only the story's changes, follow the
   project's signing policy, and verify required signatures before pushing.
   Push the implementation branch and open or reuse its pull request. Verify
   the PR targets the project's integration branch and contains the intended
   changes. Enable auto-merge if the repository permits it and the story
   requires neither a major nor a minor version bump. Apply the project's merge
   eligibility and approval rules.
3. Report the commits, PR links, and any outstanding checks. End delivery once
   the PRs are open and configured. Use
   [close-story](../close-story/SKILL.md) when the user asks to close the story.

If a required GPG key is locked or GitHub access is unavailable, pause the
blocked operation and ask the user for the help needed to resume. Reuse
completed steps after verifying their state.
