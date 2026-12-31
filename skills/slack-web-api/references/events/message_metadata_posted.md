---
source: https://docs.slack.dev/reference/events/message_metadata_posted
---

# message_metadata_posted

A message carrying metadata was sent in Slack.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message_metadata_posted",
        "app_id": "AQF4F123M",
        "bot_id": "B8241P2B34D",
        "user_id": "U123ABC456",
        "team_id": "T12F3JCAP",
        "channel_id": "CJN879K8A",
        "metadata": {
            "event_type": "task_created",
            "event_payload": {
                "id": "TK-2132",
                "summary": "New issue with the display of mobile element",
                "description": "An end user has found a problem with the new mobile container for data entry. It was reproduced in the current version of IOS.",
                "priority": "HIGH",
                "resource_type": "TASK"
            }
        },
        "message_ts": "1658903885.673769",
        "event_ts": "1658903885.673769"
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

- Delivery is limited to the metadata event types declared in the app manifest's `metadata_subscriptions` key.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
