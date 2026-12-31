---
source: https://docs.slack.dev/reference/events/reaction_removed
---

# reaction_removed

A member took back an emoji reaction.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "reaction_removed",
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

- Sent to all connected clients of users who can see the content that had the reaction.
- `user` is who performed the removal event; `item_user` created the original item and is omitted for messages without a user author, such as incoming webhook posts.
- `item` is a brief reference to what held the reaction (message, file or file comment), lighter than the objects in `reactions.list`.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
