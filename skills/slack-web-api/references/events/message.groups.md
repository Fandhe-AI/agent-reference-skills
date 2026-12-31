---
source: https://docs.slack.dev/reference/events/message.groups
---

# message.groups

Fires when a message is posted to a private channel.

## Signature / Usage

```json
{
    "token": "one-long-verification-token",
    "team_id": "T061EG9R6",
    "api_app_id": "A0PNCHHK2",
    "event": {
        "type": "message",
        "channel": "G024BE91L",
        "user": "U2147483697",
        "text": "One cannot programmatically detect the difference between `message.mpim` and `message.groups`.",
        "ts": "1355517523.000005",
        "event_ts": "1355517523.000005",
        "channel_type": "group"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T061EG9R6",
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
| Required scopes | `groups:history` |
| Delivered by | Events |

## Notes

- Private channel messages carry `channel_type` of `group` in `event`.
- Behaves much like the core `message` event; real payloads often have many more fields than the example.
- To get only messages addressed to your app, use `app_mention` instead.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
