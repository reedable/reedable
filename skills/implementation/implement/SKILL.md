---
name: implement
description: Claim and implement a development story through opening its pull request. Use when asked to start or implement a story.
---

# Implement

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

Use [claim-story-for-implementation](../steps/claim-story-for-implementation/SKILL.md)
to select or identify the story, verify its claim, and prepare or reuse its
implementation worktrees.

Before editing, you must read and follow the project instructions and the
architecture documentation that applies to the story in each implementation
repository. Use each repository’s own architecture index to find the relevant
documents when it has one. Apply those documents throughout implementation.
If you cannot find the applicable architecture documentation or it is silent on
an implementation question, inspect the relevant code and follow the prevailing
pattern in that repository.

Ask the user an architecture question only when the documentation and code
together are insufficient to resolve a required decision, or when new evidence
warrants reviewing an existing architecture decision. Present the following in
order before asking:

1. The verified evidence showing why the documentation and code are insufficient
   or why the prior decision should be reopened.
2. The specific problem the user needs to resolve.
3. The possible solutions that comply with the project’s constraints.

Present the possible solutions without recommending one. This rule governs
architecture questions in this skill.

Once setup succeeds and you have read the required documentation, work through
the story’s requirements in the verified worktrees without waiting for a
separate instruction to begin.

Use [raise-pr](../steps/raise-pr/SKILL.md) to push the implementation and
open its PR. Honor explicit scope limits from the
user. Use [close-story](../close-story/SKILL.md) when the user also asks
to close the story.

If a step is blocked, follow its blocker procedure. Explain what is preventing
progress and ask for the help needed to resume.
