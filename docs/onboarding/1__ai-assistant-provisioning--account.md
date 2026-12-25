# AI assistant provisioning

> **NOTE:**
> Start in the human operator's account.

**Step 1:** Create a new standard macOS account for the new AI assistant, e.g. `alpha`. **WARNING:** Do _not_ grant administrator access.

**Step 2:** Open Terminal. Log into the AI assistant account,

In the command below, substitute:

- `alpha`: the AI assistant account name.

```
su - alpha
```

**Step 3:** Create the development folder.

```
mkdir Development
cd Development
```

**Step 4:** Set up `~/.zshrc` in the AI assistant account home, for example,

```
cat > ~/.zshrc <<'EOF'
set -o vi
PS1='[%n] %c $ '
setopt interactive_comments
export PATH="/opt/homebrew/bin:${PATH}"
export GPG_TTY=$(tty)
export VISUAL=vim
export EDITOR="$VISUAL"

if ! cargo --version >/dev/null 2>&1; then
  rustup default stable
fi

export PATH="$(brew --prefix rustup)/bin:$PATH"
EOF
```

Apply the settings:

```
source ~/.zshrc
```

**Step 5:** Generate an SSH key.

```
ssh-keygen -t ed25519
```

**Step 6:** Print the public key and copy it from Terminal.

```
cat ~/.ssh/id_ed25519.pub
```

**Step 7:** Add the public key at [GitHub SSH keys](https://github.com/settings/keys). Choose **New SSH key**, title it `alpha`, select **Authentication Key**, paste the key, and click **Add SSH key**.

**Step 8:** Create bare repositories and linked `main` worktrees for Xaga and Reedable. Run these commands from the AI assistant's account.

```sh
mkdir -p "$HOME/Development"

clone_worktree_repo() {
    repository="$HOME/Development/$1"
    git init --bare --initial-branch=main "$repository/.git" &&
        git -C "$repository" remote add origin "git@github.com:reedable/$1.git" &&
        git -C "$repository" fetch origin &&
        git -C "$repository" worktree add --track -b main "$repository/main" origin/main
}

clone_worktree_repo xaga
clone_worktree_repo reedable
```

`<repository>/.git` holds the shared Git data. Do development work from the linked `<repository>/main` checkout or from a worktree for your branch.

**WARNING:** Before accepting GitHub's host key, verify the fingerprint against [GitHub's published fingerprints](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints). The Ed25519 fingerprint is `SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU`. Enter `yes` only if it matches.

**Step 9:** Hide the repositories in the `~/Development` folder of a VS Code workspace.

Workspaces list `~/Development` first so that AI assistant sessions start there. These settings apply to that folder only. A worktree listed in the workspace as its own folder stays visible and searchable.

```sh
mkdir -p "$HOME/Development/.vscode"
cat > "$HOME/Development/.vscode/settings.json" <<'EOF'
{
  "files.exclude": { "[!.]*": true },
  "search.exclude": {
    "[!.]*": true,
    ".agents": true,
    ".claude": true,
    ".workspace": true
  }
}
EOF
```
