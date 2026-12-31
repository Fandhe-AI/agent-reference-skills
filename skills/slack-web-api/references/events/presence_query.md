---
source: https://docs.slack.dev/reference/events/presence_query
---

# presence_query

Asks the message server for the current presence of a list of users.

## Signature / Usage

```json
{
    "type": "presence_query",
    "ids": [
        "U061F7AUR",
        "W123456"
    ]
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Your app sends this into the websocket rather than receiving it; connect first with `rtm.connect` or `rtm.start`.
- `ids` is an array of the user IDs to check, at most 500.
- Answers arrive as single or batch `presence_change` events for each queried ID.
- Rate limited. It is a one-off lookup; use `presence_sub` to subscribe to changes.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
