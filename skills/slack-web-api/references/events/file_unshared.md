---
source: https://docs.slack.dev/reference/events/file_unshared
---

# file_unshared

Reports that a file was unshared.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "file_unshared",
        "file_id": "F2147483862",
        "file": {
            "id": "F2147483862"
        }
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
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
| Required scopes | `files:read` |
| Delivered by | Events, RTM |

## Notes

- Sent to connected clients of every user who had permission to see the file.
- The payload has the file ID both in `file` and as a top-level `file_id`; fetch further details with `files.info`.
- Not raised when the workspace's file retention policy removes the file, only when a user unshares it.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
