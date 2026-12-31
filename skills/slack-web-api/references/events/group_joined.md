---
source: https://docs.slack.dev/reference/events/group_joined
---

# group_joined

Tells a user's connections that the user joined a private channel.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "group_joined",
    "channel": {
        "id": "C024242424",
        "name": "secret-plans",
        "is_group": true,
        "created": 1360782804,
        "creator": "U012121212",
        "is_archived": false,
        "is_mpim": false,
        "members": [
            "U012121212"
        ],
        "topic": {
            "value": "Plan the world domination",
            "creator": "U012121212",
            "last_set": 1360782804
        },
        "purpose": {
            "value": "To take over the world",
            "creator": "U012121212",
            "last_set": 1360782804
        }
    }
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- `channel` is a conversation object; the private channel's ID is in `channel.id`. Corrected from the official docs: the page text calls the value a string identifier, but its example carries an object.
- Existing members of the channel also receive a `group_join` message event.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
