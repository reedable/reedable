---
name: sweep-hotspot
description: Identify large, frequently changed modules and investigate whether their responsibilities have grown. Use when the user requests a code hotspot or responsibility-growth analysis.
---

# Hotspot sweep

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

Identify the repository to review and read its applicable instructions and
architecture documentation.

## Purpose and scope

Identify modules that are both frequently changed in Git history and large in
the current codebase. Their intersection can reveal accumulated responsibilities
and scope creep worth investigating for refactoring.

Size and change frequency identify candidates; they do not by themselves prove
a design problem or establish a refactoring priority.

## Procedure

1. Define and report the repository scope, history interval, module boundaries,
   and measures of change frequency and size for the run. Explain exclusions
   such as generated or vendored code and account for renames and mechanical
   changes when interpreting history.
2. Identify frequently touched modules from Git history and large modules from
   the current source. Compare the two sets and report their intersection with
   the underlying measurements and reproducible commands.
3. Read the candidate modules and relevant changes. Investigate whether their
   responsibilities have expanded, whether unrelated concerns change together,
   and whether existing architecture explains their size and activity.
4. Present supported refactoring opportunities with code references, the problem
   each would address, alternatives, costs, and risks. Distinguish observed
   responsibility growth from hypotheses requiring further investigation.
5. Let the user decide which findings warrant work and their priority. Create
   bounded transient tasks for selected investigations or refactorings; do not
   treat a hotspot ranking as approval to refactor.

## Completion criteria

Report the measurement scope, intersection, reviewed candidates, findings, and
limits. Record selected follow-up work using the project's process and follow its
applicable completion requirements.
