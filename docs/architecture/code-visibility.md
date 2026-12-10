# Code visibility

Apply [Least Visibility](../principles/least_visibility.md) to Rust and TypeScript.

## Why narrow visibility matters

A modifier that is too narrow causes a local compile error, which identifies the
caller needing access. A modifier that is too broad allows other code to depend
on the symbol. Removing that access later can break those callers.

Public symbols are part of the supported API and limit future refactoring.
Exporting unused symbols can also suppress dead-code warnings because the tools
must allow for callers outside the current module or crate. Keep the exposed API
small and review each increase in visibility. A decrease needs no justification
under this principle.

## Moving a symbol can change its reach

A symbol’s effective visibility is limited by both its own modifier and the
modules or exports through which it is reached. A `pub` item inside a
`pub(crate)` module is not external API. Moving it into a `pub mod` can expose it
without changing the item’s modifier. Check both when moving code.

## Rust

From narrowest to broadest:

```text
private (no modifier) → pub(super) / pub(in path) → pub(crate) → pub
```

- Use `pub(crate)` for items needed across modules of the same crate. Use
  `pub` only for an API an external crate needs.
- Keep modules private or crate-visible if callers need only selected items.
  Use deliberate re-exports to define the supported API.
- Methods of a public trait are public with the trait. Set visibility on the
  trait.
- Unit tests can access private items in their module. Use `pub(crate)` when
  tests in other modules need access.

## TypeScript

A symbol is local to its file until exported. Export only symbols another
file imports. Check for unused exports during review.

Keep class members `#private` or `private` unless callers need them. Use
`readonly` when the value should not be reassigned.
