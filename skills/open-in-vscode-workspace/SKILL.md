---
name: open-in-vscode-workspace
description: Create, rescan, or open a VS Code multi-root workspace for the checked-out worktrees on a story branch.
---

# Open in VS Code workspace

Before following this skill, read and follow the [Assistant role](../../docs/assistant-role.md).

1. Resolve the full story branch from the request, the active story's project
   guide, or the current story worktree. Prefer an explicit branch. If multiple
   active stories could match, ask which story. Identify the directory that
   contains the related repositories or their bare repositories.
   Use the story file supplied in the request or locate it in the project's
   stories repository using its documented layout. The shared layout is
   `<state>/<category>/<story-slug>/README.md`, where the branch gives the category
   and slug. Use the exact file if it exists. A branch may have no story file.
2. Run the bundled Python 3 script with the repository container and exact
   branch. It scans that directory and its immediate repository children using
   Git's worktree registry, including linked worktrees outside the container.

   ```sh
   python3 /path/to/open-in-vscode-workspace/scripts/sync_workspace.py \
     --root /path/to/Development --branch bugfix/example
   ```

   The default file is `.workspace/bugfix/example.code-workspace` under
   the repository container. For an existing workspace dedicated to that
   story, pass its path with `--workspace`. The script always lists the
   repository container as the first top-level folder so new AI assistant
   sessions start there and discover the shared skills. Matching worktrees
   follow it. The container's `.vscode/settings.json`, created during
   [account provisioning](../../docs/onboarding/1__ai-assistant-provisioning--account.md),
   hides the repositories in that folder, so that search covers only the
   worktrees in the workspace. Rescanning preserves other workspace
   configuration.
   Pass `--story /path/to/<story-slug>/README.md` when the story file exists so VS Code
   opens it in the editor with the workspace.
   Use `--no-open` if the user requests file-only operation.

3. Report the workspace path, matching repositories, and whether VS Code was
   launched or focused. An open VS Code workspace normally refreshes its
   folders when its workspace file changes. If the folder list is visibly
   stale, run **Developer: Reload Window** in that workspace only when desktop
   control is available. Otherwise report that reload is needed. Do not reload
   an unrelated window or claim to have verified the GUI from CLI output.
   When desktop control is available, confirm that the story file is active
   in the intended workspace and run **View: Pin Editor** if the tab is
   unpinned. Otherwise report that pinning requires the editor command.

Use existing worktrees. Creating a workspace does not require Git branches,
checkouts, worktrees, or remote changes.
