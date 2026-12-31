---
source: https://docs.slack.dev/reference/events/external_org_migration_started
---

# external_org_migration_started

Reports that an external workspace began migrating to an Enterprise organization.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "external_org_migration_started",
    "team": {
        "id": "TXXXXXXXX",
        "is_migrating": true
    },
    "date_started": 1551398400
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Sent to all connections.
- `team` is the migrating external workspace; `date_started` is when its migration began.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
