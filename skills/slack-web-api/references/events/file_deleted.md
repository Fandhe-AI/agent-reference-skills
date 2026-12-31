---
source: https://docs.slack.dev/reference/events/file_deleted
---

# file_deleted

Reports that a file was deleted.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "file_deleted",
        "file_id": "F2147483862",
        "event_ts": "1361482916.000004"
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

- Sent to all connected clients in the workspace.
- Unlike most file events, the event has no `file` object: the ID of the deleted file is in `file_id`.
- Not raised when the workspace's file retention policy removes the file, only for deletion by a user.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
