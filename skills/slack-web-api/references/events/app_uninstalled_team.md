---
source: https://docs.slack.dev/reference/events/app_uninstalled_team
---

# app_uninstalled_team

Fires when an app is uninstalled from a team or organization.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "app_uninstalled_team",
        "app_id": "A015CA1LGHG",
        "app_name": "my-admin-app",
        "app_owner_id": "U013B64J7MSZ",
        "user_id": "U013B64J7SZ",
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
- `app_id`, `app_name` and `app_owner_id` identify the app and its owner; `user_id` is who uninstalled it, if available.
- `team_id` and `team_domain` identify the team it was removed from; `event_ts` is when.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
