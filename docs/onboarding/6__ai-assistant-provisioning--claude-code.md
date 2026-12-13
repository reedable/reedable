# AI assistant provisioning — Claude Code

Claude Code must be installed and signed in for the AI assistant account.

Start in the AI assistant's shell (`su - alpha`, substituting the actual account name for `alpha`).

**Step 1:** Link the shared Reedable skills.

Claude Code finds a project skill at `.claude/skills/<name>/SKILL.md`.
Reedable groups skills in category directories, so link each skill directory
individually. These commands use the `reedable/main` checkout set up during
[account provisioning](1__ai-assistant-provisioning--account.md):

```sh
mkdir -p ~/Development/.workspace
mkdir -p ~/Development/.workspace/.claude/skills
find ~/Development/reedable/main/skills -name SKILL.md | while read -r file; do
  dir=$(dirname "$file")
  ln -sn "$dir" ~/Development/.workspace/.claude/skills/"$(basename "$dir")"
done
```

The links are available to sessions started in `~/Development/.workspace`. Run
the commands again after a skill is added or moved. `ln` reports `File exists`
for a name that is already linked and leaves that link unchanged. If a skill
moved, delete its old link first.

**Step 2:** Start a new Claude Code session from `~/Development/.workspace`, run
`/skills`, and confirm that `implement` appears in the list.
