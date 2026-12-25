# AI assistant provisioning — Claude Code

Claude Code must be installed for the AI assistant account.

Start in the AI assistant's shell (`su - alpha`, substituting the actual account name for `alpha`).

**Step 1:** Keep Claude Code's files in `~/Development/.claude`.

Claude Code stores its settings, sign-in, sessions, and skills in `~/.claude`
unless `CLAUDE_CONFIG_DIR` names another directory. Set it before signing in:

```sh
mkdir -p ~/Development/.claude
echo 'export CLAUDE_CONFIG_DIR="$HOME/Development/.claude"' >> ~/.zshenv
source ~/.zshenv
```

If VS Code is open, quit and reopen it. Sessions started from VS Code use the
value that was set when it opened.

**Step 2:** Link the shared Reedable skills.

Claude Code finds these skills at `~/Development/.claude/skills/<name>/SKILL.md`.
Reedable groups skills in category directories, so link each skill directory
individually. These commands use the `reedable/main` checkout set up during
[account provisioning](1__ai-assistant-provisioning--account.md):

```sh
mkdir -p ~/Development/.claude/skills
find ~/Development/reedable/main/skills -name SKILL.md | while read -r file; do
  dir=$(dirname "$file")
  ln -sn "$dir" ~/Development/.claude/skills/"$(basename "$dir")"
done
```

The links are available to every Claude Code session in the account. Run
the commands again after a skill is added or moved. `ln` reports `File exists`
for a name that is already linked and leaves that link unchanged. If a skill
moved, delete its old link first.

**Step 3:** Start a new Claude Code session from `~/Development`, sign in, run
`/skills`, and confirm that `implement` appears in the list.
