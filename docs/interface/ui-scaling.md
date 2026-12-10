# UI scaling

Use `rem` for UI lengths, including spacing, borders, and screen-reader-only
dimensions. Express lengths in `rem` in documentation and examples as well.

Browser computed styles return lengths in pixels. Normalize those
measurements by the root font size in tests and verify that the UI scales
when the root font size changes.
