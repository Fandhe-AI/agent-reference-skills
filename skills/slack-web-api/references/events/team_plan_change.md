---
source: https://docs.slack.dev/reference/events/team_plan_change
---

# team_plan_change

The workspace's billing plan changed.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "team_plan_change",
    "plan": "std",
    "can_add_ura": false,
    "paid_features": [
        "feature1",
        "feature2"
    ]
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Current possible plan values are the empty string, `comp`, `std` and `plus`.
- Sent to all connections of the workspace.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
