---
source: https://docs.slack.dev/reference/events/channel_left
---

# channel_left

Tells a user's connections that the user left a channel.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "channel_left",
        "channel": "C123ABC456"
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
| Required scopes | `channels:read` |
| Delivered by | Events, RTM |

## Notes

- Delivery for public channels is inconsistent: it is sometimes sent and sometimes withheld.
- Clients should close the channel in response, so leaving in one client closes it in the others.
- Existing channel members also receive a `channel_leave` message event.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
