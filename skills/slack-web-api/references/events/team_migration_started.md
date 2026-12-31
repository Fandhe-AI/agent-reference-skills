---
source: https://docs.slack.dev/reference/events/team_migration_started
---

# team_migration_started

The workspace is about to move to a different server.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "team_migration_started"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- The websocket closes immediately after this event is sent.
- Start reconnecting right away by calling `rtm.start` again.
- `rtm.start` may occasionally return `migration_in_progress`; wait a few seconds and retry, waiting longer if the error persists.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
