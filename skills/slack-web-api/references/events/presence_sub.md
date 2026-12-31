---
source: https://docs.slack.dev/reference/events/presence_sub
---

# presence_sub

Subscribes your connection to presence events for chosen users.

## Signature / Usage

```json
{
    "type": "presence_sub",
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

- Send it into the websocket (it is not received) after connecting with `rtm.connect` or `rtm.start`; `ids` is the array of user IDs.
- Each request must carry the complete subscription list: omitted IDs are unsubscribed, and new ones are added by including them in the array.
- Newly added users trigger single or batch `presence_change` events with their current status; already subscribed users emit nothing until their status changes.
- Rate limited. For one-off lookups over RTM, use `presence_query`.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
