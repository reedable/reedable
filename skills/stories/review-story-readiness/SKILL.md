---
name: review-story-readiness
description: Have a fresh independent agent assess a development story's readiness. Use when the user explicitly requests an independent story review or re-review.
---

# Review Story Readiness

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

1. Identify the story, its stories repository, and the project it affects.
   Read the applicable story guide and repository instructions. Ask if the
   review target is ambiguous.
2. Spawn a fresh reviewer with no inherited conversation history
   (`fork_turns="none"` where supported). Give the reviewer the story path,
   relevant repository paths, and the absolute path to the
   [first-principles skill](../../first-principles/SKILL.md). In the spawn
   prompt, explicitly instruct the reviewer to read and apply first-principles
   for the affected project before assessing the story, then give it a neutral
   request to assess readiness. Let the reviewer read the story and its
   evidence directly. Keep author conclusions, earlier verdicts, and suspected
   findings out of the prompt. Use a fresh reviewer and the same
   first-principles instruction for a requested re-review.
3. Ask the reviewer to assess the project's readiness criteria, including
   [shared readiness guidance](../../../docs/development/story-workflow.md#story-readiness)
   where the project adopts it. Ask for a verdict supported by file and line
   references, with concrete blockers distinguished from optional
   improvements. Keep the review read-only.
4. Ask the reviewer to also report where an implementer would likely overstep the
   boundaries that the first-principles documents set. For each place, ask for the
   story line, the principle or rule, and what the implementer would likely do.
   Keep this report separate from the readiness verdict. A story does not
   restate principles, so a missing restatement is not a blocker.
5. Wait for the independent verdict and the overstep report, and report both to
   the user. If delegation is unavailable, report that the independent review
   could not run. Keep the review results in the work report. Changes to the
   story or its status require a separate request.
