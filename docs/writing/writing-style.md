# Writing style

## Audience and content

- **User Guide and product training:** address the reader as “you.” Explain
  workflows through actions and visible outcomes, using actual UI labels. Start
  with the situation and task; include implementation details only when they
  help the reader act or understand a consequence.
- **Interface and engineering training:** address the trainee as “you” and the
  person whose experience they design as “the user.” Introduce implementation
  terms before relying on them and connect explanations to their effects.
- **Technical documentation:** name components, APIs, files, and saved values
  precisely. Explain contracts, reasons, exceptions, and limits needed to
  implement or review the system. Use “the user” for product behavior and “you”
  for instructions to the reader.

Keep instructions concise and ordered around the task. Introduce example names
and objects before using them. Use screenshots where they clarify an action or
outcome, with meaningful alternative text; recordings need equivalent written
steps. Verify behavior against code and the app, distinguishing implemented
behavior from proposals and target designs.

Quote current UI labels exactly. If a label conflicts with this guide, raise an
explicit UI copy correction rather than inventing a different label in instructions.

## Shared language

State the rule or behavior directly. Name the component, file, value, or user
operation involved. Explain established technical terms when their meaning is
not clear from context. Use inline code formatting for identifiers and paths.

Avoid invented technical labels, extended metaphors, slogans, and abstract
phrases that require the person reading the document to reconstruct the operation. For example,
“the command passes the saved color to the indexing job” explains more than
“committed intent crosses the boundary.” Describe the actual check or saved
state rather than giving it an impressive name.

Keep requirements, exceptions, measurements, and known limits explicit when
simplifying prose. Clearer language must not silently change a design decision
or make a security claim stronger than the available evidence.

## Terminology

Use a stable name for each person, product part, and operation. Do not alternate
synonyms for variety when they could suggest different things.

Use **stories repository** when referring to the Git repository that holds
story files. Do not call it a **tracker**.

Use visible UI labels when explaining controls and views. Preserve code names,
file paths, and quoted output exactly, marking identifiers as code. If a code
name differs from the prose term, explain the relationship on first use.

## UI copy

UI copy includes labels, buttons, tooltips, empty states, progress, confirmations,
and errors. Follow the shared terminology and use the same wording for the same
action. These rules guide new and revised copy; they do not imply that every
existing label already conforms.

- Capitalize as described in [Capitalization](#capitalization). Short labels and
  buttons need no terminal period; punctuate complete explanatory sentences
  normally.
- Name actions with specific verbs and objects where context does not identify
  the object: **Remove Shortcut**, rather than **OK**. Keep labels short without
  obscuring their effect. Tooltips may explain an action but must not be its only
  accessible name or the only source of an essential consequence.
- Distinguish navigation, removal from a collection, and deletion of saved data.
  Confirmations state the affected object and consequence; the action button
  names the operation. Explain security consequences before the user decides.
- Empty states say what is empty and offer an available next step. Distinguish
  empty results, loading, and unavailable content. Unavailable does not mean deleted.
- Progress names the operation in progress; claim completion only when success
  is known. Communicate status independently of animation, following the
  [motion convention](../interface/motion.md).
- Errors explain what failed, what is known about saved changes, and an available
  next step. Describe observed failure without guessing its cause or blaming the
  user or website. “We can’t find this topic” does not claim it was deleted.
  Keep diagnostics out of primary copy unless they help the user decide what to do.

### Capitalization

Follow Apple's Human Interface Guidelines for macOS. This section is a shortcut:
the first list repeats what Apple states, with a link to look it up. The second
records the project's conventions where Apple's guidelines are silent.

**Apple states:**

- Use title-style capitalization for the visible text of buttons, menu items, and
  menu titles
  ([Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons),
  [The menu bar](https://developer.apple.com/design/human-interface-guidelines/components/system-experiences/the-menu-bar/)).
- A dialog or alert title that is a complete sentence uses sentence case and
  ending punctuation. A title that is a fragment uses title style without ending
  punctuation. Alert buttons use title style
  ([Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)).
- A button or menu item that needs more input before it acts ends with an
  ellipsis (…), such as one that opens a dialog or another window.

**Conventions where Apple is silent:**

- Tooltips use sentence case, even when the control's label uses title style.
- A control with a visible label needs no separate accessible name; the label is
  its name. An icon-only control has no visible label, so its accessible name
  repeats its tooltip.
- Headings, descriptive text, and other labels use sentence case, preserving
  product names and established visible names.

## Training lessons and quizzes

Give each question one correct option and explain every answer. Introduce the
scenario and named objects before asking what the reader would do or see.
Give each scenario enough context to stand alone. Use direct questions and
parallel answers. Avoid double negatives and unexplained shorthand.

Before publishing, read the lesson from the trainee's position and verify
the examples, references, answers, and feedback.
