---
source: https://docs.slack.dev/reference/events/team_profile_reorder
---

# team_profile_reorder

A Workspace Admin changed the order of the profile field definitions.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "team_profile_reorder",
    "profile": {
        "fields": [
            {
                "id": "Xf06054AAA",
                "ordering": 0
            }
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

- For each reordered definition the payload gives only `id` and `ordering`.
- Sent to all workspace connections; clients should update immediately where appropriate.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
