---
source: https://docs.slack.dev/reference/events/team_profile_delete
---

# team_profile_delete

A Workspace Admin deleted profile field definitions.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```jsonc
{
    "type": "team_profile_delete",
    "profile": {
        "fields": [
            "Xf06054AAA",
            ...
        ]
    }
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Only the `id` of each deleted definition is included.
- Sent to all workspace connections; clients should update immediately where appropriate.
- The official page lists no required scope.
- The official example is abridged with `...`, so it is not strict JSON.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
