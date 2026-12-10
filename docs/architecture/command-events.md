# Command events and jobs

When a command knows which action the user took, pass that action and the
relevant saved values to downstream consumers as typed data. This lets the
consumer act on the change without rereading data and inferring what happened
from a generic file-change event.

Set the [priority](../principles/decision_ownership.md#scheduling-priority) of any
resulting job according to who needs its result and when.
