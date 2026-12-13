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
   repository container's `.workspace` directory as the first top-level
   folder so new Codex sessions can start there and discover the shared
   skills. Matching worktrees follow it. Rescanning preserves other workspace
   configuration.
   Use `--no-open` if the user requests file-only operation.

3. Report the workspace path, matching repositories, and whether VS Code was
   launched or focused. An open VS Code workspace normally refreshes its
   folders when its workspace file changes. If the folder list is visibly
   stale, run **Developer: Reload Window** in that workspace only when desktop
   control is available. Otherwise report that reload is needed. Do not reload
   an unrelated window or claim to have verified the GUI from CLI output.

Use existing worktrees. Creating a workspace does not require Git branches,
checkouts, worktrees, or remote changes.
