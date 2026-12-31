---
source: https://docs.slack.dev/reference/events/call_rejected
---

# call_rejected

Fires when a user rejects a call.

## Signature / Usage

```json
{
    "token": "12345FVmRUzNDOAu12345h",
    "team_id": "T123ABC456",
    "api_app_id": "BBBU04BB4",
    "event": {
        "type": "call_rejected",
        "call_id": "R123ABC456",
        "user_id": "U123ABC456",
        "channel_id": "D123ABC456",
        "external_unique_id": "123-456-7890"
    },
    "type": "event_callback",
    "event_id": "Ev123ABC456",
    "event_time": 1563448153,
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ]
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Applies to calls shared with the user in a DM and unfurled with help from the `link_shared` event.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
