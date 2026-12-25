---
name: raise-pr
description: Verify changes, commit and push them, and open a pull request. Use when asked to deliver story changes or directly asked to commit, push, or open a PR.
---

# Raise PR

Before following this skill, read and follow the [Assistant role](../../../../docs/assistant-role.md).

A question about a delivered PR calls for an explanation. A new change to the
PR requires authorization for that action.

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
3. A project's own rule on draft PRs supersedes this one; follow it. Otherwise,
   raising a PR as a draft is prohibited. Open every PR ready for review. If you
   judge that a PR must be a draft, first explain the justification to the user
   clearly, including what a draft changes about its delivery, and get their
   permission to keep it in draft. Do not open it as a draft or convert it to
   one until they grant it. An explicit request from the user for a draft is
   permission. Your own wish for review or to hold back auto-merge is not.
   Check the repository's auto-merge setting separately. Enable
   auto-merge for every ready PR when the repository permits it, the changes
   require neither a major nor a minor version bump, and the project's merge
   eligibility and approval rules permit it. Follow any explicit instruction
   from the user to leave auto-merge off. A request to stack a PR or change its
   base changes the target branch. Apply the same eligibility rules to that
   target, including when auto-merge would merge the child into its parent
   immediately. An exception requires an explicit user instruction or a
   verified unmet condition from this step.
4. In each affected repository, commit only the intended changes, follow the
   [Git commit signing rule](../../../../docs/git/git-signing.md), and verify
   signatures before pushing.
   Carry out the requested delivery steps using the resolved branches. When
   opening or reusing a PR, use the planned draft or ready status. If it meets
   the conditions in step 3, run the bundled auto-merge helper with the
   resolved target branch and full verified head commit. Use the merge method
   permitted by the repository.

   ```sh
   python3 /path/to/raise-pr/scripts/enable_auto_merge.py \
     --repo OWNER/REPOSITORY --pr NUMBER --base TARGET_BRANCH \
     --head FULL_COMMIT_ID --method merge
   ```

   The helper checks the target and head before requesting auto-merge and
   confirms that GitHub enabled it or merged the PR. A changed target or head
   blocks delivery. Resolve that discrepancy before retrying. The helper also
   supplies the expected head to GitHub CLI. The target checks are separate
   GitHub reads.
5. If a PR was opened or updated, read it back before reporting delivery.
   Verify the integration branch and intended changes. For an open PR, verify
   its draft or ready status and auto-merge setting. If enabling auto-merge
   merged the PR immediately, verify and report the merged state.
   Report the commits, PR links, and any outstanding checks. For each open
   PR with auto-merge off, report which condition in step 3 was unmet or which
   explicit user instruction required leaving it off. If the PR meets all
   conditions and auto-merge is still off, run the helper from step 4 and read
   the PR back again. If auto-merge cannot be enabled on an eligible PR, for any
   reason, including a local permission check, report it to the user as a
   delivery blocker. Do not leave it off on your own judgment.
   Use [close-story](../../close-story/SKILL.md) when the user asks to close the
   story.
   Use [monitor-pr](../monitor-pr/SKILL.md) when the user asks to monitor the PR.

If a required GPG key is locked or GitHub access is unavailable, pause the
blocked operation and ask the user for the help needed to resume. Reuse
completed steps after verifying their state.
