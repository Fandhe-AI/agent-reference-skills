---
source: https://docs.slack.dev/reference/events/external_org_migration_started
---

# external_org_migration_started

Reports that an external workspace began migrating to an Enterprise organization.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "external_org_migration_started",
        "team": {
            "id": "TXXXXXXXX",
            "is_migrating": true
        },
        "date_started": 1551398400
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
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
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
