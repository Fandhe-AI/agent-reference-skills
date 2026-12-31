---
source: https://docs.slack.dev/reference/events/app_context_changed
---

# app_context_changed

Reports that the context changed while an app was visible.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "app_context_changed",
        "context": {
            "entities": [
                {
                    "type": "slack#/types/channel_id",
                    "value": "C01234ABDCE",
                    "team_id": "T0ABCDE6543"
                }
            ]
        }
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
| Required scopes | `assistant:write` |
| Delivered by | Events |

## Notes

- The `context` property describes what the user is viewing, with `entities` sorted by relevance. When there are no entities, `context` is an empty object (`"context": {}`).
- Requires the `agent_view` app manifest feature to be enabled.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
