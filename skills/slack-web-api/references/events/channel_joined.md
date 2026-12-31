---
source: https://docs.slack.dev/reference/events/channel_joined
---

# channel_joined

Tells a user's connections that the user joined a channel.

## Signature / Usage

```jsonc
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "channel_joined",
        "channel": {
            ...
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
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Existing channel members may also receive a `channel_join` message event.
- `member_joined_channel` is the newer and more dependable alternative.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed. It is abridged with `...`, so it is not strict JSON.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
