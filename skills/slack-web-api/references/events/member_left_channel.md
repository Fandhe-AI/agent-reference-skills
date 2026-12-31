---
source: https://docs.slack.dev/reference/events/member_left_channel
---

# member_left_channel

Fires when a user leaves a public or private channel.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "member_left_channel",
        "user": "W123ABC456",
        "channel": "C123ABC456",
        "channel_type": "C",
        "team": "T123ABC456"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "W123ABC456",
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
| Required scopes | `channels:read`, `groups:read` |
| Delivered by | Events, RTM |

## Notes

- `user` is the leaver's ID, `channel` the public or private channel ID, `team` the workspace the user is from.
- `channel_type` is a single letter for the kind of channel. Private channels predating March 2021 have `G`-prefixed IDs, while newer public and private ones both start with `C`; use `conversations.info` to determine the type.
- Supports bot user subscriptions, and workspace subscriptions for tokens with at least one of `channels:read` or `groups:read`. Delivery follows those scopes: private channel departures require `groups:read`.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
