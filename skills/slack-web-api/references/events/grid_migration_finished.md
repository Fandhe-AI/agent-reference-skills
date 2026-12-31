---
source: https://docs.slack.dev/reference/events/grid_migration_finished
---

# grid_migration_finished

Reports that a workspace with your app installed completed migration to an Enterprise organization.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "TXXXXXXXX",
    "api_app_id": "AXXXXXXXXX",
    "event": {
        "type": "grid_migration_finished",
        "enterprise_id": "EXXXXXXXX"
    },
    "type": "event_callback",
    "event_id": "EvXXXXXXXX",
    "event_time": 1234567890
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- The outer payload's `team_id` identifies the migrating workspace.
- Subscribe to `grid_migration_started` to learn when it began.
- Stop API and platform operations for the workspace during migration. Duration varies by workspace, and a long period of unavailability is to be expected.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
