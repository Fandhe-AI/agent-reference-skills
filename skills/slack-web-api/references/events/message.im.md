---
source: https://docs.slack.dev/reference/events/message.im
---

# message.im

Fires when a message is posted in a direct message channel.

## Signature / Usage

```json
{
    "token": "one-long-verification-token",
    "team_id": "T123ABC456",
    "api_app_id": "A0PNCHHK2",
    "event": {
        "type": "message",
        "channel": "D024BE91L",
        "user": "U2147483697",
        "text": "Hello hello can you hear me?",
        "ts": "1355517523.000005",
        "event_ts": "1355517523.000005",
        "channel_type": "im"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U2147483697",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev0PV52K21",
    "event_time": 1355517523
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | `im:history` |
| Delivered by | Events |

## Notes

- Direct messages carry `channel_type` of `im` in `event`.
- Behaves much like the core `message` event; real payloads often have many more fields than the example.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
