# Git worktrees

Create a linked worktree only when the user explicitly requests one or an
authorized workflow requires one. A request to create a branch alone does not
authorize a worktree.

Use the repository's existing layout. For a bare repository at
`<repo>/.git` with linked worktrees under `<repo>/`, use `<repo>/` as the
worktree base. Run shared Git operations from the bare repository and edit
files from the appropriate linked checkout. For a regular repository with
linked worktrees under `<repo>-worktree/`, use that sibling directory as
the base.

Before running `git worktree add` or `git worktree move`, verify that the
destination path relative to the worktree base exactly matches the full
branch name. Preserve slashes as directory separators. For example, the
branch `feature/article-deletion` belongs at
`<worktree-base>/feature/article-deletion/`.
