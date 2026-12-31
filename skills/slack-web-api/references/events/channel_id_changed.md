---
source: https://docs.slack.dev/reference/events/channel_id_changed
---

# channel_id_changed

Reports that a channel was given a new ID.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "channel_id_changed",
        "old_channel_id": "G012Y48650T",
        "new_channel_id": "C012Y48650T",
        "event_ts": "1612206778.000000"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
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
| Delivered by | Events |

## Notes

- Sent when a user initiates external sharing of a private channel through Slack Connect, which permanently changes its ID. Only covers private channels your app can access.
- Replace stored `old_channel_id` values with `new_channel_id`; later posts, lookups and other operations need the new ID.
- Channel IDs can change for other reasons, but this event currently covers only the Slack Connect case.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
