---
source: https://docs.slack.dev/reference/events/team_pref_change
---

# team_pref_change

A workspace preference was changed.

## Signature / Usage

Adapted (not in the official docs): the Events API wrapper around the event is removed.

```json
{
    "type": "team_pref_change",
    "name": "slackbot_responses_only_admins",
    "value": true
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Goes to every connection in the workspace; where appropriate, clients should apply the change immediately.
- The official page lists no required scope.
- Corrected from the official docs: the sample wraps the event in an Events API payload, but only RTM delivers it, and [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) sends the bare event object over the WebSocket.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
