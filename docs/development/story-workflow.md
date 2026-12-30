# Story workflow

Use this guide when a project's stories repository adopts the shared Reedable
story format and lifecycle. The project guide supplies its repository paths,
publishing rules, and completion requirements.

## Organization

Ideas can be prose, drawings, code snippets, runnable experiments, or
collections of artifacts. Keep only ideas that are not represented by stories.
When an idea becomes one or more stories, delete the idea file in the same
change. When only part of an idea becomes a story, keep only the part that
the stories do not cover. Apply this rule regardless of which story
directory holds the work.

Stories describe remaining work. Each story has its own directory, which lives in
one of four lifecycle directories.

- **`backlog/`** — items needing review, grooming, splitting, or prerequisite decisions before they can be selected.
- **`deferred/`** — reviewed items deliberately deprioritized from upcoming work.
- **`available/`** — bounded items ready to be picked up without further grooming or unresolved prerequisite decisions.
- **`active/`** — the small set of items currently selected for implementation or investigation.

Story directories live one category level below their lifecycle directory. A story
directory holds the task document, `README.md`, and any
[test scripts](#story-tests) in `tests/`. Move and delete the directory as a whole.
Ideas remain in `ideas/` until they become stories. An idea does not need a
directory.

Review moves a backlog item to `available/` when it is ready for selection or to
`deferred/` when it is deliberately deprioritized. A deferred item moves to
`available/` when reconsidered and made eligible for selection; an available or
active item may return to `deferred/` when explicitly deprioritized. Selection
moves an available item to `active/`. Move tasks rather than copying them between
states. There is no `done` state: delete the task when its remaining work is
resolved rather than retaining a completion report or task history. Code and
durable documentation must not cite transient tasks in any state.

Treat work that must land in sequence as parts of the same story. Use
a shared group slug with a distinct modifier for each part and record the
order in each part. Both can live in `available/` once their scope and prerequisite
decisions are settled. Claim the dependent story only after its prerequisite
work lands.

## Transient task structure

The purpose of a transient task document is to define the limits of work: what must change, what is out of scope where ambiguous, and how to tell when the task is complete. It is a working specification, not a progress report or a pitch.

Include only information needed to implement or verify the task. State each point once; do not repeat requirements as work items or expand references into explanations. Omit motivational prose and commentary about the document itself. Bound investigations by a specific question or coverage and a completion condition; avoid catch-all work such as “audit other error paths.”

Transient task documents use these sections, in order:

- **Summary** — the problem or desired outcome and the scope of the remaining task.
  Use an optional **Evidence and examples** subsection for concrete details
  needed to understand the issue, reproduce it, or verify the fix. Include
  triggering inputs or URLs, fixtures, exact errors or prompts, observed
  behavior, and measurements or estimates with their conditions as applicable.
- **Development style** — whether to develop the story agentically or by rapid
  iteration, and why. See [Development style](#development-style).
- **Sequencing** (optional) — the order in which related stories must land.
- **Requirements** — the conditions the remaining work must satisfy.
- **Tests** (when the story has test scripts) — for each script, where it goes in
  the project and what it proves. See [Story tests](#story-tests).
- **Compliance** (when applicable) — a security, accessibility, policy, or legal
  obligation specific to the story and the evidence required to verify it.
  Principles, architecture documents, and conventions apply to every story;
  do not restate them here.
- **Out of scope** (optional) — nearby changes the story deliberately excludes. Include this section when an implementer could reasonably expect those changes to be part of the story.
- **Remaining work** (optional) — concrete outstanding work that the requirements alone do not make clear. Omit this section when the requirements already describe what remains. Add it when work carries across sessions or needs a handoff, and record only the outstanding steps or blockers.
- **References** — links to relevant durable documentation, code, and related tasks.

Every story in a `test/` category directory states its **Question**, **Outcome**, and **Implications**.
State what the test should confirm or find out, what evidence the report to the
user must contain, and what the possible results would mean. Keep product
changes in a separate story.

When reformatting a story, preserve the evidence and examples that still matter
to implementation or verification. Keep the details in the story even when a
reference also points to their source. Distinguish observed results from
estimates and behavior that still needs verification.

Keep transient tasks focused on remaining work. Do not include completed-work summaries, implementation history, or lists of resolved items. Remove work as it is completed. Lasting decisions and descriptions of implemented behavior belong in durable documentation.

## Development style

Every story recommends one of two styles, so that the user knows before
implementation starts whether it needs their judgment along the way. The user can
override the recommendation.

- **Agentic** — the assistant implements the story through its pull request without
  waiting for the user. Recommend it when tests, checks, and the requirements can
  show that the work is right.
- **Rapid iteration** — the assistant shows the user the running result early and
  often, and adjusts it to their feedback. Recommend it when the result depends on
  something only a person can judge, such as how an interaction feels.

State the recommended style and the reason in a sentence or two. For rapid
iteration, also list the **points to judge**. For each one, state:

- the question the user will answer
- the behavior to build first, so that there is something to see
- how to bring that behavior up in the running product

List only what the user has to see to judge. A decision that they can make without
seeing the result belongs in the requirements before the story is ready.

### Choosing the style

The user chooses the style when implementation starts, as the
[implement skill](../../skills/implementation/implement/SKILL.md) describes. Record
the choice in this section, so that a later session does not ask again.

When the user chooses agentic development for a story that recommends rapid
iteration, every point to judge must be settled before the first edit. The user
chooses one of these for each point:

- **Decide now.** The user makes the product decision. Write it into
  **Requirements** and remove the point.
- **Hand over.** The assistant builds the behavior that the story says to build
  first. Move the point to a [verification handoff](#verification-handoff), where the
  user judges the finished result. The story stays active until they do.

## Story tests

Script a story's tests while writing the story, and keep them in the story's
`tests/` directory. They travel with the story and become a permanent part of the
project when it is claimed. A story that has nothing to test with a script has no
`tests/` directory.

In the story's **Tests** section, separate the two kinds of test:

- Tests of new behavior, which fail until the story is implemented.
- Protection tests, which pass today and must keep passing.

Also list the behavior that the scripts do not cover.

The scripts in the story are the ones that count until the story is claimed.
Claiming copies them into the project and fits the copies to its current code. That
may change how a test reaches the code, such as names, paths, and setup. It may not
change what the test proves. From then on, the project's copies count, and the
originals in the story stay as they were written.

## Story, branch, and worktree names

Use `<state>/<category>/<story-slug>/README.md` for the story and
`<category>/<story-slug>` for its Git branch. Follow the shared
[Git worktree conventions](../git/git-worktrees.md) when choosing the checkout path.

Use kebab case within the slug. Closely related stories can use a shared
`<group-slug>--<part-slug>` to sort together. Choose one category per story.

- `bugfix/` — correct behavior that differs from its documented or intended behavior.
- `hotfix/` — urgently correct a problem in a released version.
- `feature/` — add or improve product behavior, or implement a planned internal change.
- `release/` — prepare or publish a release.
- `spike/` — resolve a bounded question before scoping implementation.
- `test/` — verify current behavior and report the observed results.

Record applicable compliance obligations in the story's **Compliance** section.
When a spike identifies implementation work, use the category for the resulting
implementation story.

Already claimed stories with legacy filenames retain their existing story,
branch, and worktree names through closure.

## Story readiness

**Run an independent review only when the user explicitly asks for one.**
This applies to initial reviews and follow-up reviews after edits. Assess
ordinary story readiness yourself without delegating.

Check for unresolved decisions, contradictions, missing acceptance criteria,
unsupported scope, and conflicts with applicable principles, architecture, and
conventions. A story does not restate principles, architecture documents, or
conventions; do not treat an omitted restatement as a gap. Verify relevant
claims against code. Resolve concrete blockers before declaring the story
ready. When a decision belongs to the user, explain the evidence and options.
A [point to judge](#development-style) that states the behavior to build first is not
an unresolved decision and does not block readiness.

Use [review-story-readiness](../../skills/stories/review-story-readiness/SKILL.md)
for a requested independent review.

## Verification handoff

Verification accompanies implementation. Run every applicable check that can
run in the available environment. When a required check depends on unavailable
access, hardware, or a desktop session, or when the user chose to
[hand over a point to judge](#choosing-the-style), record the outstanding verification in a
**Verification handoff** subsection under **Remaining work** in the original story.
Add **Remaining work** if the story does not already have that section.

- Identify the exact commit to verify and the branch or other published location
  where the tester can obtain it. State the required environment, setup, and
  fixtures. Give the human tester exact steps or a runnable script, expected
  results, and the evidence to record for each outstanding check.
- Push the implementation and the updated story so the tester can access both.
  In the work report, state what passed, what prevented the remaining checks,
  and where to find the handoff subsection.
- Report the observed results in the work report. If a check fails, report the
  evidence and track the remaining work in the story. Apply the
  project's story completion rules once verification is complete.
