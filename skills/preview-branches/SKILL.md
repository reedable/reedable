---
name: preview-branches
description: Merge in-flight branches into a local develop worktree so the user can validate them together before their pull requests merge. Use when asked to preview, integrate, or try branches on develop, or to update, rebuild, or check that preview.
---

# Preview branches

Before following this skill, read and follow the [Assistant role](../../docs/assistant-role.md).

The preview is a local `develop` branch, checked out in its own worktree. It
holds `origin/main` plus the branches being validated, and it can be rebuilt from
them. Each branch normally reaches `main` through its own pull request. The user
sometimes delivers the branches together in one pull request from `develop`,
such as when GitHub is under heavy load.

A request to preview branches authorizes merging them into `develop` and
rebuilding it. It does not authorize changing the branches being previewed.
Push `develop` or open a pull request from it only when the user asks.

1. Identify the repository and the exact branches from the request. To try a
   single branch by itself, offer to run it from its own worktree instead.
2. Run `git config rerere.enabled` in the repository. If it is not `true`, set
   it with `git config rerere.enabled true`. Git then records each conflict
   resolution and reuses it when the same conflict recurs, in any worktree of
   that repository.
3. Run the bundled Python 3 script. If no worktree has `develop` checked out,
   ask before creating one according to the
   [Git worktree conventions](../../docs/git/git-worktrees.md).

   ```sh
   python3 /path/to/preview-branches/scripts/preview.py \
     --repository /path/to/repository add feature/example bugfix/example
   ```

   - `add BRANCH...` merges branches into `develop` and tracks them.
   - `update` merges new commits from the tracked branches.
   - `remove BRANCH...` stops tracking branches and rebuilds without them.
   - `rebuild` fetches, resets `develop` to `origin/main`, and merges the
     tracked branches that have not landed. Use it after pull requests merge.
   - `status` lists the tracked branches and whether `develop` includes them.

   The script merges the local branch when there is one, and otherwise
   `origin`'s.
4. When the script reports unresolved conflicts, resolve them in the `develop`
   worktree, keeping the intent of both branches. Ask the user when the two
   sides make incompatible choices. Commit the merge, then run `update` to
   merge the remaining branches. If a recorded resolution is wrong, run
   `git rerere forget PATH` during the conflict and resolve it again.
5. Make every other fix on the branch it belongs to, then run `update`. An edit
   made only on `develop` is missing from that branch's pull request, and a
   rebuild discards it. This includes edits added to a merge commit beyond its
   conflicts, which the script cannot detect.
6. `rebuild` and `remove` refuse to run when `develop` has commits that are on
   no other branch. Show the user those commits. Amending or rebasing a tracked
   branch leaves its old commits on `develop`; if that explains all of them, use
   `rebuild --force`. Otherwise, ask before discarding them. The replaced
   `develop` stays at `refs/preview/previous` until the next rebuild.
7. When the user asks for a pull request from `develop`, check with `status` that
   it includes only the branches they want to deliver, and name those branches
   in the pull request. Follow [raise-pr](../implementation/steps/raise-pr/SKILL.md).
   Until it merges, `rebuild` and `remove` refuse to run, because `origin/develop`
   has commits that `origin/main` lacks. If it closed without merging, ask before
   using `rebuild --force`.
8. Report the branches included, any that landed or were skipped, and how each
   conflict was resolved, including those resolved from recordings. A clean
   merge does not show that the branches work together. Say which checks ran,
   and leave validation to the user.
