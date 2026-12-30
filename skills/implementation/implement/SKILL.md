---
name: implement
description: Claim and implement a development story through opening its pull request. Use when asked to start or implement a story.
---

# Implement

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

Then read and follow the [first-principles skill](../../first-principles/SKILL.md)
for the project that the story affects. Do this before claiming the story or reading
its code. Do not wait for the user to ask for it, and do not skip it because the
story seems clear. If you already completed it for that project in this session, do
not repeat it. Before the first edit, list the documents you read. If one that
applies is missing from the list, read it first.

Use [claim-story-for-implementation](../steps/claim-story-for-implementation/SKILL.md)
to select or identify the story, verify its claim, and prepare or reuse its
implementation worktrees.

After the claim and before the first edit, settle the story's
[development style](../../../docs/development/story-workflow.md#development-style). If
the story has no such section, make the recommendation yourself as that document
describes and add it to the story. If the user already chose a style, in their
request or in the story, do not ask which style they want. Any points to judge must
still be settled as below.

- When the story recommends agentic development, say so in one line and continue
  without waiting.
- When it recommends rapid iteration, tell the user why, list the points to judge,
  and ask which style they want. Wait for the answer.
- When the user chooses agentic development over that recommendation, ask them to
  decide now or hand over each point to judge, as
  [Choosing the style](../../../docs/development/story-workflow.md#choosing-the-style)
  describes. Do not decide for them. Update and publish the story before the first
  edit.

In rapid iteration, build the behavior that the story says to build first, then show
the user how to see each point to judge in the running product. Adjust it to their
feedback until they accept it. Write each answer into the story's requirements and
remove the point. Open the PR only when no points remain, because it merges
automatically. Use the [rapid-iteration skill](../../rapid-iteration/SKILL.md) when
the user wants to try the branch together with others.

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

Once setup succeeds, the development style is settled, and you have read the
required documentation, work through the story’s requirements in the verified
worktrees without waiting for a separate instruction to begin.

**Overengineering is prohibited, and there are no exceptions.** Build only what the
story requires, with the smallest change that meets it.

- Use the functions, types, and patterns that the project already has. Do not write
  a second version of something that exists.
- Do not add an abstraction, layer, trait, service, queue, setting, dependency, or
  test tooling that the story does not name.
- Do not build for a future need, or handle a case that cannot occur.
- Do not refactor, rename, or clean up code that the story does not need changed.

Before the first edit, list every function, type, column, file, and test that you
plan to add or change, each with the story requirement that needs it. Drop anything
that has no requirement. Check each remaining item against the principles and
architecture documents that you read, and change any item that violates one. Post the
list and continue without waiting.

Before opening the PR, compare the whole diff with the list. Remove anything that is
not on it, or show the requirement that made it necessary. Check the diff against the
same documents, and fix every violation.

Work that the story names is settled, whatever its size. Build it without asking. If
a requirement cannot be met without something that the story does not name, stop and
show the user why before building it.

Use [raise-pr](../steps/raise-pr/SKILL.md) to push the implementation and
open its PR. Honor explicit scope limits from the
user. Use [close-story](../close-story/SKILL.md) when the user also asks
to close the story.

If a step is blocked, follow its blocker procedure. Explain what is preventing
progress and ask for the help needed to resume.
