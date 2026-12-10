# Verification

Before the final formatting check, review the affected documentation against
the implementation. Search relevant documentation, user guides, and training
for names, controls, or behavior that changed. Check each match in context and
update descriptions that no longer match the implementation.

For prose-only changes, review the content against the request and applicable
instructions and run the repository's formatting checks. Changes to executable
examples, doctests, generated inputs, or configuration that affects builds or
runtime behavior require the checks for their effects.

For behavior changes, identify the affected behavior and dependencies, then
run checks that establish those requirements. Include relevant checks for
each part of a mixed change. Determine scope from the work being delivered.
Accompanying prose and unrelated working-tree changes leave that scope intact.

Broaden verification when affected dependencies, failures, or unresolved
uncertainty provide a concrete reason. Run the full suite when the affected
work or an applicable requirement calls for it.

Follow the [formatting conventions](formatting.md) and the
[verification handoff](story-workflow.md#verification-handoff) if a required
check needs another environment.
