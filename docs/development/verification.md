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

Follow the [formatting conventions](../code/formatting.md) and the
[verification handoff](story-workflow.md#verification-handoff) if a required
check needs another environment.

## Reproducible browser captures

Use the same browser version, operating system, and installed fonts for
repeated captures. Hold the viewport, device scale, theme, motion preference,
locale, and timezone constant. Position the pointer outside interactive
controls to keep hover states consistent.

Wait for fonts and initial rendering before the first capture. After each
action, wait for its observable result. Use the same settings and waits for
recordings.

## Artifact integrity

Record the origin of an expected checksum, which immutable artifact it
identifies, and the trust assumptions behind it. A matching checksum shows
that the bytes match the chosen artifact. The result depends on the provenance
of the expected value and the integrity of the verifier and its configuration.

Describe how the checksum was checked before recording it. Observations from
the same machine and network can share a failure or compromise. Report any
independent checks and their limits. Functional checks establish that the
observed artifact works for the tested use. Safety requires separate evidence.

## Retrying release and CI jobs

When retrying a failed job, reuse the verified source and outputs from the
successful jobs if the workflow requires the same commit or artifact. Retry
only the failed jobs or recovery step where the workflow supports it. Preserve
the original outputs before their retention period expires when recovery must
be delayed.
