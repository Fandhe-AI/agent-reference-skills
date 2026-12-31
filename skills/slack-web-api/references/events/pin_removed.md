---
source: https://docs.slack.dev/reference/events/pin_removed
---

# pin_removed

An item was unpinned from a channel.

## Signature / Usage

```jsonc
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "pin_removed",
        "user": "U123ABC456",
        "channel_id": "C02ELGNBH",
        "item": {
            "..."
        },
        "has_pins": false,
        "event_ts": "1360782804.083113"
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
| Required scopes | `pins:read` |
| Delivered by | Events, RTM |

## Notes

- Delivered to every member of the channel.
- `has_pins` indicates that the channel still has other pinned items.
- The example is adjusted: trailing commas in the official sample were removed. It is abridged with `...`, so it is not strict JSON.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
