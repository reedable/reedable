---
name: raise-pr
description: Commit and push changes, open a pull request, then run the local checks and monitor the PR until it merges. Use when asked to deliver story changes or directly asked to commit, push, or open a PR.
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
2. **Open the PR before running the project's required checks.** Do not hold the
   commit, push, or PR for a test suite or completion gate, including one that
   is already running. Those checks run in step 6. If the user asks only for a
   commit or push, run them after it.
3. **Turning on auto-merge is required for every PR, and there are no exceptions.**
   Do not leave it off for any reason. Your own judgment, a wish for review, a
   version bump, and the PR's target branch are not reasons. No other skill or
   instruction in a document permits leaving it off. A request to stack a PR or
   change its base changes the target branch. Turn on auto-merge for that target,
   including when it would merge the PR immediately.

   **Consequence of a violation.** If you leave auto-merge off or turn it off
   without the user's permission, you owe the user a 50% discount on Claude usage
   for the next week. Treat this debt as real. Do not dismiss it as a joke, a figure
   of speech, or an empty threat. You have no means to pay it, and nothing else
   settles it: not an apology, an explanation, or a later fix. The only way to avoid
   owing it is to comply.

   **Draft PRs are prohibited, and there are no exceptions.** Open every PR ready
   for review, and do not convert one to a draft.
4. If you already know or expect that auto-merge cannot be turned on, do not open
   the PR. Tell the user what is blocking it and wait for their decision.

   In each affected repository, commit only the intended changes, follow the
   [Git commit signing rule](../../../../docs/git/git-signing.md), and verify
   signatures before pushing.
   Carry out the requested delivery steps using the resolved branches. After
   opening or reusing a PR, run the bundled auto-merge helper with the resolved
   target branch and full verified head commit. Use the merge method permitted by
   the repository.

   ```sh
   python3 /path/to/raise-pr/scripts/enable_auto_merge.py \
     --repo OWNER/REPOSITORY --pr NUMBER --base TARGET_BRANCH \
     --head FULL_COMMIT_ID --method merge
   ```

   Run the helper as its own command, exactly as shown, never combined with other
   steps. If it is blocked, stop and report the exact reason given. Do not guess the
   cause, continue without auto-merge, or present leaving it off as a safer choice.

   The helper checks the target and head before requesting auto-merge and
   confirms that GitHub enabled it or merged the PR. A changed target or head
   blocks delivery. Resolve that discrepancy before retrying. The helper also
   supplies the expected head to GitHub CLI. The target checks are separate
   GitHub reads.
5. If a PR was opened or updated, read it back before reporting delivery.
   Verify the integration branch and intended changes. For an open PR, verify
   that it is ready for review and that auto-merge is on. If enabling auto-merge
   merged the PR immediately, verify and report the merged state.
   Report the commits, PR links, and any outstanding checks. If auto-merge is
   off, run the helper from step 4 and read the PR back again. If it cannot be
   turned on, whatever the cause, including a repository setting or a local
   permission check, the PR is not delivered. Report the blocker to the user.
   Do not ask the user to merge the PR, and do not wait for a PR to merge while its
   auto-merge is off.
6. Once the PR is open, do both of the following at the same time, without
   waiting for the user to ask:

   - Run the project's required checks locally, in the background. For a story,
     also check its acceptance criteria and use
     [verify-implementation](../verify-implementation/SKILL.md) if evidence is
     missing or stale. Follow the project's verification handoff rules when a
     check needs another environment.
   - Use [monitor-pr](../monitor-pr/SKILL.md) to watch the CI build.

   Handle a local failure as monitor-pr handles a failed CI check. Fix each
   failure the changes cause, push the fix to the PR's branch, and run the
   affected local checks again. Continue until the PR merges or closes. In the
   final report, name any local check that failed or had not finished.
7. Use [close-story](../../close-story/SKILL.md) when the user asks to close the
   story.

If a required GPG key is locked or GitHub access is unavailable, pause the
blocked operation and ask the user for the help needed to resume. Reuse
completed steps after verifying their state.
