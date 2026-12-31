---
source: https://docs.slack.dev/reference/events/presence_change
---

# presence_change

A member's presence status changed.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "presence_change",
    "user": "U123ABC456",
    "presence": "away"
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Only dispatched for users subscribed via `presence_sub` (required since January 2018); `rtm.start` no longer reports current presence. A manual change also sends `manual_presence_change` to all of that user's connected clients.
- Two shapes: a single `user` ID string (deprecated form), or a `users` array of users changing to the same status. Libraries should handle both.
- Pass `batch_presence_aware=1` to `rtm.start` or `rtm.connect` to get batched events with `users` instead of `user`; a lone change then arrives as a one-item array.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
