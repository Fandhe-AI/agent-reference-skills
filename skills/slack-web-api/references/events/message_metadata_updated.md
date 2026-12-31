---
source: https://docs.slack.dev/reference/events/message_metadata_updated
---

# message_metadata_updated

The metadata on a message was modified.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message_metadata_updated",
        "channel_id": "CJN879K8A",
        "event_ts": "1658906295.002200",
        "previous_metadata": {
            "event_type": "task_created",
            "event_payload": {
                "id": "TK-2132",
                "summary": "New issue with the display of mobile element",
                "description": "An end user has found a problem with the new mobile container for data entry. It was reproduced in the current version of IOS.",
                "priority": "HIGH",
                "resource_type": "TASK"
            }
        },
        "app_id": "AQF4F123M",
        "bot_id": "B8241P2B34D",
        "user_id": "U123ABC456",
        "team_id": "T12F3JCAP",
        "message_ts": "1658905974.587109",
        "metadata": {
            "event_type": "task_created",
            "event_payload": {
                "id": "TK-2135",
                "summary": "New issue with the display of mobile element",
                "description": "An end user has found a problem with the new mobile container for data entry. It was reproduced in the current version of IOS.",
                "priority": "HIGH",
                "resource_type": "TASK"
            }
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
| Required scopes | `metadata.message:read` |
| Delivered by | Events |

## Notes

- Alongside `metadata`, the payload has `previous_metadata` so you can see what changed.
- Only the metadata event types in your manifest's `metadata_subscriptions` key are delivered to the app.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
