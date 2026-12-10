# DRY and Single Source of Truth

> Every piece of knowledge must have a single, unambiguous, authoritative representation within a system.

Andy Hunt and Dave Thomas, [_The Pragmatic Programmer_, Tip 15](https://media.pragprog.com/titles/tpp20/dry.pdf#page=6)

## DRY — Don't Repeat Yourself

Identify what must change together. A rule, decision, or fact should have one
authoritative source. Other representations can reference it or be derived
from it. Independent copies can drift as fixes and decisions reach them at
different times.

When multiple callers enforce the same rule, share an implementation that
preserves their contracts. Similar-looking code can encode independent rules
that need to evolve separately. Before consolidating, check whether the callers
actually rely on the same behavior.

If multiple implementations of the same rule must remain, document the rule,
where it is authoritative, and where the other implementations live. If
consolidation would change behavior, explain the tradeoffs and seek a decision
under [Decision Ownership](decision_ownership.md).

## Single Source of Truth

Apply DRY to persisted data by naming one authoritative source for each fact.
Indexes, caches, and other derived views can hold copies for a specific use.
They must be rebuildable from their authoritative inputs.

- **Declare what owns each fact.** Be specific about fields and relationships
  when a record combines authoritative and derived values.
- **Define the write paths.** A change to a fact goes through its owner's
  write path. Document which producers can update each derived copy and
  how recovery rebuilds it.
- **Design for stale or missing copies.** Specify when readers can use a
  derived view, how it catches up after a write, and how it recovers after
  interruption or loss. Resolve disagreements using the authoritative source.

For example, a search index can store text from saved documents for fast
lookups. An edit updates the saved document, and the indexer refreshes its
entry. If the two disagree, the document wins. If the index is lost, rebuild
it from the saved documents.

## Recovery after interrupted writes

For a multi-step write, document what can remain after an interruption, which
durable checkpoints support retry, and how recovery detects and repairs
unfinished work from authoritative data. Cover abrupt interruption as well
as graceful shutdown.
