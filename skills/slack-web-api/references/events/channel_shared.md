---
source: https://docs.slack.dev/reference/events/channel_shared
---

# channel_shared

Reports that a channel is now shared with an external workspace.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "channel_shared",
        "connected_team_id": "E163Q94DX",
        "channel": "C123ABC456",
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

- Triggered when a shared channel is created, a channel is converted to shared, or another external workspace joins an existing shared channel.
- `connected_team_id` is the workspace that joined; an ID starting with `E` is an organization ID. `channel` is the public or private channel's ID.
- Available as a bot user subscription or a workspace event subscription. Delivery depends on granted permissions and their context; private-channel events need private-channel read access.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
