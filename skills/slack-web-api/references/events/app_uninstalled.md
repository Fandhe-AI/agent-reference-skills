---
source: https://docs.slack.dev/reference/events/app_uninstalled
---

# app_uninstalled

Fires when your app is completely uninstalled.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "app_uninstalled"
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
| Delivered by | Events |

## Notes

- An app counts as uninstalled only once its last user and bot tokens are revoked.
- `tokens_revoked` events should also arrive, but ordering is not guaranteed: one may come after `app_uninstalled`.
- In the outer payload, `team_id` is the workspace that uninstalled and `api_app_id` is the app.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
