---
source: https://docs.slack.dev/reference/events/group_left
---

# group_left

Tells a user's connections that the user left a private channel.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "group_left",
        "channel": "G02ELGNBH"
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
| Required scopes | `groups:read` |
| Delivered by | Events, RTM |

## Notes

- Clients should close the channel in response, so leaving in one client closes it in the others.
- `channel` is the private channel's string ID.
- Existing members also receive a `group_leave` message event.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
