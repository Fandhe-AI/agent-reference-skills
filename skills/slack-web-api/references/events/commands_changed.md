---
source: https://docs.slack.dev/reference/events/commands_changed
---

# commands_changed

Reports that a workspace slash command was added, removed or changed.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "commands_changed",
        "event_ts": "1361482916.000004"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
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
| Required scopes | — |
| Delivered by | RTM |

## Notes

- Sent to every connection in the workspace.
- Only Slack's web client uses it, as the related slash command metadata APIs are still unstable. Other clients should ignore it until those are released.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
