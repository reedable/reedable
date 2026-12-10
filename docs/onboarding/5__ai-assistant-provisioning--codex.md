# AI assistant provisioning — Codex CLI

The human operator must have installed Codex CLI through Homebrew (`brew install --cask codex`), making it available to all accounts.

In [ChatGPT Security Settings](https://chatgpt.com/settings/security), enable **Enable device code sign-in for Codex, Excel, PowerPoint, and Word** for the ChatGPT account whose subscription will be used.

Start in the AI assistant's shell (`su - alpha`, substituting the actual account name for `alpha`).

**Step 1:** Start Codex from the development workspace.

WARNING: `codex` and `codex exec` use the directory you launch them from as their working directory. Login is saved for the AI assistant account regardless of directory; you do not need to sign in every session.

```
cd ~/Development
codex
```

**Step 2:** Select **Sign in with Device Code**.

**Step 3:** Open the displayed URL in the human operator's browser, sign in with the ChatGPT account, and enter the code. Complete sign-in.

**Step 4:** Link the shared Reedable skills in the workspace.

In the AI assistant's shell, go to the workspace where you set up
`reedable/main` during [account provisioning](1__ai-assistant-provisioning--account.md).
Run the following commands from that directory:

```sh
cd ~/Development
mkdir -p .agents/skills
ln -s ../../reedable/main/skills .agents/skills/reedable-skills
```

Start a new Codex session from the workspace and type `$` to confirm that
`start-story-implementation` appears in the skill picker.
