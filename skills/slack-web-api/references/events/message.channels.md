---
source: https://docs.slack.dev/reference/events/message.channels
---

# message.channels

Fires when a message is posted to a public channel.

## Signature / Usage

```json
{
    "token": "one-long-verification-token",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "channel": "C123ABC456",
        "user": "U123ABC456",
        "text": "Live long and prospect.",
        "ts": "1355517523.000005",
        "event_ts": "1355517523.000005",
        "channel_type": "channel"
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
    "event_time": 1355517523
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | `channels:history` |
| Delivered by | Events |

## Notes

- Public channel messages carry `channel_type` of `channel` in `event`.
- Behaves much like the core `message` event; real payloads often have many more fields than the example.
- To get only messages addressed to your app, use `app_mention` instead.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
