---
source: https://docs.slack.dev/reference/events/reaction_added
---

# reaction_added

A member reacted to an item with an emoji.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "reaction_added",
        "user": "U123ABC456",
        "reaction": "thumbsup",
        "item_user": "U222222222",
        "item": {
            "type": "message",
            "channel": "C123ABC456",
            "ts": "1360782400.498405",
            "channel_type": "channel"
        },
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
| Required scopes | `reactions:read` |
| Delivered by | Events, RTM |

## Notes

- Sent to all connected clients of users who can see the content reacted to.
- `user` is who added the reaction; `item_user` is who created the original item. `item_user` is absent for messages not authored by a user, such as incoming webhook posts.
- `item` is a brief reference to the target (message, file or file comment), lighter than the structures from `reactions.list`.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
