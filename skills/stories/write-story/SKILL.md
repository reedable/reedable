---
name: write-story
description: Draft or update a development story from an idea, request, or existing draft using the target project's story format and readiness rules.
---

# Write Story

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

1. Decide whether the request makes the outcome and scope clear. If it does,
   go ahead without asking the user to repeat or confirm them. If it does not,
   invoke [gather-requirements](../steps/gather-requirements/SKILL.md) and
   continue from step 2 with the requirements the user confirms.
2. Identify the target project and its stories repository. Read the story
   guide and relevant project instructions before drafting. Follow the
   [shared story workflow](../../../docs/development/story-workflow.md) where the project
   adopts it, along with its project-specific rules.
   If the stories repository or its guide is ambiguous, ask where to write the story.
3. Search the stories repository for existing stories and ideas about the same work. Update
   the existing story when it covers the same outcome. When turning an idea into
   a story, follow the project's rules for retaining or retiring the idea.
4. State the outcome, scope, and observable acceptance criteria. Preserve
   relevant evidence, prerequisites, and decisions from the request or draft.
   Verify claims against the relevant code or documentation as needed. If
   gather-requirements did not run, check the request for conflicts as its
   step 5 describes. Flag
   unresolved decisions that materially affect scope or readiness and bring
   decisions that belong to the user back to them.
5. Recommend a [development style](../../../docs/development/story-workflow.md#development-style)
   and write that section of the story. When you update a story, check that its
   recommendation and points to judge still fit, and add the section if it is
   missing. Take the points to judge from the request and the behavior that the
   story changes. If the user says that they want to see something before deciding,
   record it as a point to judge.
6. Where the project adopts [story tests](../../../docs/development/story-workflow.md#story-tests),
   script the tests while writing the story. Run them against the project's current
   code in a temporary copy, and delete the copy afterward. Confirm that each test of
   new behavior fails because that behavior is missing, and that each protection test
   passes. List the tests in the story as that section describes.
7. Save the story using the project's format and status rules. Place it in a
   ready state only when it meets the project's readiness criteria. Otherwise,
   use the appropriate draft or backlog state and record what remains unresolved.
   Follow the user's scope and the project's publishing rules.
8. Report the story location, its status, its recommended development style with any
   points to judge, its test results, and any decisions still needed. End after
   writing the story unless the user also asks to start implementation.
