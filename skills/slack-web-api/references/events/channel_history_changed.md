---
source: https://docs.slack.dev/reference/events/channel_history_changed
---

# channel_history_changed

Reports bulk changes to a channel's message history.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "channel_history_changed",
        "latest": "1358877455.000010",
        "ts": "1361482916.000003",
        "event_ts": "1361482916.000004"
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
| Required scopes | `channels:history`, `groups:history`, `mpim:history` |
| Delivered by | Events, RTM |

## Notes

- Sent to all clients in the channel. Those holding cached messages older than `latest` should reload the channel history.
- Usually caused by a workspace admin importing channel data.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
