---
source: https://docs.slack.dev/reference/events/channel_joined
---

# channel_joined

Tells a user's connections that the user joined a channel.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```jsonc
{
    "type": "channel_joined",
    "channel": {
        ...
    }
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Existing channel members may also receive a `channel_join` message event.
- `member_joined_channel` is the newer and more dependable alternative.
- The official page lists no required scope.
- The official example is abridged with `...`, so it is not strict JSON.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
