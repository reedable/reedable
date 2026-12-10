---
name: raise-pr
description: Verify changes, commit and push them, and open a pull request. Use when asked to deliver story changes or directly asked to commit, push, or open a PR.
---

# Raise PR

Before following this skill, read and follow the [Assistant role](../../../../docs/assistant-role.md).

1. Before changing Git state, follow each affected repository's instructions to
   its applicable workflow and read its branching and delivery rules. Identify
   the intended changes, any associated story, and the exact branches needed
   for the requested operations, including the PR target when opening a PR.
   Resolve these from the project rules and the user's instructions. Apply
   shared story conventions only where the project adopts them. If the
   applicable workflow or a required branch cannot be determined, or if the
   instructions conflict, ask the user to resolve the uncertainty. Wait for
   their answer before creating or switching branches, committing, pushing,
   or opening a PR. If you ask for approval of a proposed branch name, wait
   for explicit approval of that name.
2. Verify the intended changes using the project's required checks. For a
   story, check its acceptance criteria and use
   [verify-implementation](../verify-implementation/SKILL.md) if evidence is
   missing or stale. Follow the project's verification handoff rules when
   a check needs another environment.
3. Before opening or updating a PR, determine whether it should be ready for
   review or draft under the user's instructions and the project's delivery
   rules. Check the repository's auto-merge setting separately. A ready PR
   should have auto-merge enabled when the repository permits it, the changes
   require neither a major nor a minor version bump, and the project's merge
   eligibility and approval rules permit it. Identify any reason to leave
   auto-merge off.
4. In each affected repository, commit only the intended changes, follow the
   [Git commit signing rule](../../../../docs/git/git-signing.md), and verify
   signatures before pushing.
   Carry out the requested delivery steps using the resolved branches. When
   opening or reusing a PR, use the planned draft or ready status and enable
   auto-merge if eligible.
5. If a PR was opened or updated, read it back before reporting delivery.
   Verify its draft or ready status, integration branch, intended changes, and auto-merge setting.
   Report the commits, PR links, any outstanding checks, and the specific
   reason for each PR with auto-merge off. Use
   [close-story](../../close-story/SKILL.md) when the user asks to close the story.

If a required GPG key is locked or GitHub access is unavailable, pause the
blocked operation and ask the user for the help needed to resume. Reuse
completed steps after verifying their state.
