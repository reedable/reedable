---
name: sweep-verb-consistency
description: Audit repository identifiers and prose for verbs that diverge from documented project vocabulary. Draft findings and proposed code, documentation, or vocabulary changes as a backlog story.
---

# Verb consistency sweep

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

1. Identify the repository, its stories repository, and the audit scope. Read
   both repositories' instructions, the applicable
   [story workflow](../../../docs/development/story-workflow.md), the shared
   [naming vocabulary](../../../docs/code/naming-vocabulary.md), and the
   project's vocabulary documents. Use the documented definitions, including
   any layer-specific meanings. Record the audited revision.
2. Inventory the verbs in function names, job and event variants, and CLI
   command names. Inventory verbs used to describe those operations in scoped
   comments, logs, CLI help, and durable documentation. Split identifiers and
   account for inflections and noun uses in context. Record each use by path
   and line. Search for references and alternate spellings, including those
   outside the scope when identifying callers or rename effects.
3. Read definitions, relevant callers, and command or job handlers. Describe
   what each operation does at its caller's layer. Report every undefined verb
   and every defined verb used with a different meaning. For each use, cite the
   location, identify the operation, and name the documented verb that fits
   or state that none fits. Report equivalent operations named with different
   verbs. Preserve distinctions where operations differ materially.
4. Draft a story in the project's backlog using its story format. Include the
   scope, revision, vocabulary references, evidence for the findings, and
   proposed corrections. Apply this precedence to each finding:
   - Prefer an existing verb whose documented meaning matches the operation
     at the caller's layer. Propose renaming the identifier in code when it
     diverges, and updating related prose as needed. If the identifier already
     conforms and only the prose diverges, propose a prose correction.
   - If no documented verb fits and a new term would describe the operation
     accurately, propose a vocabulary addition. Include the term's definition
     and explain how it differs from the closest existing verbs.
   - If an exception may be warranted, explain why, identify the specific uses
     it would cover, and describe its costs and risks.

   Describe the effects on code, tests, logs, CLI text, and documentation,
   including compatibility effects. Put decisions about renames, vocabulary
   additions, and exceptions to the human developer. Write only the backlog
   draft during the audit.

5. Check the draft against the inventory for omissions, including occurrences
   in prose and variants, and check each proposal against the documented
   definition. Report the draft path and any audit limits.
