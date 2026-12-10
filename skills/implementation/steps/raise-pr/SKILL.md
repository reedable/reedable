---
name: raise-pr
description: Verify story changes, commit and push them, and open a pull request. Use when asked to push a story or open its PR.
---

# Raise PR

Before following this skill, read and follow the [Assistant role](../../../../docs/assistant-role.md).

1. Identify the story, its implementation branches, and the project's delivery
   rules. Check that the final changes meet the acceptance criteria and required
   checks. Use [verify-implementation](../verify-implementation/SKILL.md) if evidence is missing
   or stale. Follow the project's verification handoff rules when a check needs
   another environment.
2. Before opening or updating a PR, determine whether it should be ready for
   review or draft under the user's instructions and the project's delivery
   rules. Check the repository's auto-merge setting separately. A ready PR
   should have auto-merge enabled when the repository permits it, the story
   requires neither a major nor a minor version bump, and the project's merge
   eligibility and approval rules permit it. Identify any reason to leave
   auto-merge off.
3. In each affected repository, commit only the story's changes, follow the
   [Git commit signing rule](../../../../docs/git/git-signing.md), and verify
   signatures before pushing.
   Push the implementation branch and open or reuse its PR with the planned
   draft or ready status. Enable auto-merge for every eligible PR.
4. Before reporting delivery, read back each PR. Verify its draft or ready
   status, integration branch, intended changes, and auto-merge setting.
   Report the commits, PR links, any outstanding checks, and the specific
   reason for each PR with auto-merge off. Use
   [close-story](../../close-story/SKILL.md) when the user asks to close the story.

If a required GPG key is locked or GitHub access is unavailable, pause the
blocked operation and ask the user for the help needed to resume. Reuse
completed steps after verifying their state.
