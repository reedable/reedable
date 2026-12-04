# Single Source of Truth

**Every persisted fact has one authoritative source. Derived representations
must be rebuildable from their authoritative inputs.**

- **Declare what owns each fact.** Be specific about fields and relationships
  when a record combines authoritative and derived values.
- **Define the write paths.** A change to a fact goes through its owner's
  write path. Document which producers may update each derived copy and
  which recovery paths can rebuild it.
- **Design for stale or missing copies.** Specify when readers may use a
  derived view, how it catches up after a write, and how it recovers after
  interruption or loss. Resolve disagreements using the authoritative source.

For example, a search index can serve lookups while saved documents own their
text. An edit updates the document through its write path, and the indexer
refreshes the derived entry. If the index is lost, rebuild it from the saved
documents.

[DRY](dry.md) states the broader principle of authoritative knowledge.
Single Source of Truth applies it to data ownership, writes, and recovery.
