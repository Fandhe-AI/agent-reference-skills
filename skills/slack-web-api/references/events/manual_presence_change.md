---
source: https://docs.slack.dev/reference/events/manual_presence_change
---

# manual_presence_change

Fires on all of a user's connections when that user changes their presence manually.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "manual_presence_change",
    "presence": "away"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Clients can use it to update local state.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
