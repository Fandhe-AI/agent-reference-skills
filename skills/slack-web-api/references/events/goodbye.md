---
source: https://docs.slack.dev/reference/events/goodbye
---

# goodbye

Signals that the server expects to close the connection soon.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "goodbye"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Timing of the close is unspecified. Clients should reconnect to avoid losing data.
- It may also appear when an RTM WebSocket reaches its 8-hour maximum, or when the workspace has been inactive for more than two minutes.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
