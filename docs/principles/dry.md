# DRY — Don't Repeat Yourself

> Every piece of knowledge must have a single, unambiguous, authoritative representation within a system.

Andy Hunt and Dave Thomas, [_The Pragmatic Programmer_, Tip 15](https://media.pragprog.com/titles/tpp20/dry.pdf#page=6)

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
