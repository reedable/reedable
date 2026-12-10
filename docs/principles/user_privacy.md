# User Privacy

**Minimize what the recipient can learn about the user and the application
while completing the task. Make every disclosure truthful.**

Before sending information, consider both what you send and what you omit.
An unusual pattern of omitted fields can help a recipient recognize the
application or link the user's requests. Judge a change by what the recipient
can infer from the whole request. Where a protocol requires a disclosure,
provide accurate information.

If a feature needs to disclose more, explain what will be shared, with whom,
and why before the user decides. Keep any exception limited to the affected
task or recipient. See [Secure by Default](secure_by_default.md).

For example, a request for a public article needs its URL. It can omit an
optional header that reveals which feed led the reader there.

## State that links requests

Review changes to connection reuse, session tickets, cookies, and cache
validators for privacy effects. A recipient can use retained state to
recognize a returning client or link its requests. Assess what a recipient
can learn when a connection or client starts retaining state across tasks.
