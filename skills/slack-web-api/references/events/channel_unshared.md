---
source: https://docs.slack.dev/reference/events/channel_unshared
---

# channel_unshared

Reports that an external workspace was removed from a shared channel.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "channel_unshared",
        "previously_connected_team_id": "E163Q94DX",
        "channel": "C123ABC456",
        "is_ext_shared": false,
        "event_ts": "1561064063.001100"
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
| Required scopes | `channels:read`, `groups:read` |
| Delivered by | Events |

## Notes

- `previously_connected_team_id` is the removed workspace; an ID starting with `E` is the removed organization's ID.
- `channel` is the public or private channel's ID. `is_ext_shared` stays `true` while the channel is still shared externally, otherwise `false`.
- Available as a bot user subscription or a workspace event subscription. Delivery depends on granted permissions and their context; private-channel events need private-channel read access.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
