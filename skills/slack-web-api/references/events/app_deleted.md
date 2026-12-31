---
source: https://docs.slack.dev/reference/events/app_deleted
---

# app_deleted

Fires when an app is deleted from a team or organization it belongs to.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "app_deleted",
        "app_id": "A015CA1LGHG",
        "app_name": "my-admin-app",
        "app_owner_id": "U013B64J7MSZ",
        "team_id": "E073D7H7BBE",
        "team_domain": "ACME Enterprises",
        "event_ts": "1700001891.279278"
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
| Required scopes | `admin.apps:read` |
| Delivered by | Events |

## Notes

- Only organization-wide apps can subscribe.
- `app_id`, `app_name` and `app_owner_id` identify the deleted app and its owner.
- `team_id` and `team_domain` identify the team it was deleted from; `event_ts` is the deletion time.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
