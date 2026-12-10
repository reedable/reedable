---
name: sweep-dead-code
description: Audit a repository for unused code and unnecessarily broad visibility. Use when the user requests a dead-code or unused-export sweep.
---

# Dead-code sweep

Before following this skill, read and follow the [Assistant role](../../../docs/assistant-role.md).

Identify the repository and selected scope. Read its instructions, visibility
rules, and verification requirements. Use the project's configured unused-code
tools where available. Include exposed symbols that those tools or compiler
warnings can miss.

1. Investigate each candidate's consumers before changing it. Check production,
   build, script, fixture, and test uses as applicable. Account for dynamic
   references, generated entry points, and supported public APIs.
2. Remove confirmed dead code and narrow visibility for symbols needed only by
   internal consumers, within the authorized scope. Treat static-analysis
   suppressions as fixes for demonstrated false positives. Raise unresolved
   public API or scope decisions with the user.
3. Rerun the relevant static analysis and affected checks. Follow the project's
   completion requirements for the changes made.

Report the scope, evidence and disposition for each finding, unresolved
decisions, and any checks that could not run. Record follow-up work using the
project's process.
