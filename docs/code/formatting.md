# Formatting

Formatting is a completion requirement for repository changes, including
documentation and formatting-only work. Use the repository's configured
formatter and toolchain.

Run the formatter after editing supported files. Review the diff to confirm
the changes are mechanical and preserve behavior and document meaning. For
formatting-only changes, run checks proportionate to the files and components
affected.

Run the repository-wide formatting check after the final edits. Resolve
failures in the checked files and rerun the check if subsequent edits change
them. A Git whitespace check alone does not establish formatter compliance.

Rust source follows the repository toolchain's standard `rustfmt` output.
Run the Cargo workspace formatting checks in addition to any formatter for
other file types.

Report formatting when there is a failure, blocker, or consequence that
requires attention, or when the user asks for the results.
