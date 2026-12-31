---
source: https://docs.slack.dev/reference/events/subteam_updated
---

# subteam_updated

An existing User Group's details or membership changed.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "subteam_updated",
        "subteam": {
            "id": "S516MPG9X",
            "team_id": "T0GMXV71T",
            "is_usergroup": true,
            "is_subteam": true,
            "name": "My User Group Test",
            "description": "User Group Test",
            "handle": "user-group-test",
            "is_external": false,
            "date_create": 1492655498,
            "date_update": 1595814882,
            "date_delete": 0,
            "auto_type": null,
            "auto_provision": false,
            "enterprise_subteam_id": "",
            "created_by": "U0GN26UBG",
            "updated_by": "U0GN26UBG",
            "deleted_by": null,
            "prefs": {
                "channels": [
                    "CJG07GZDK"
                ],
                "groups": []
            },
            "users": [
                "U123ABC456",
                "U0GNBSG1G",
                "U0K0XMM2R",
                "U1FLR7FB8",
                "U3S7347ED",
                "U5ZR5M0FM",
                "U600XRXS9"
            ],
            "user_count": 7,
            "channel_count": 0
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
| Required scopes | `usergroups:read` |
| Delivered by | Events, RTM |

## Notes

- Fires for changes to name, description or handle as well as members, and may also occur when the group is disabled.
- `users` is truncated at 500 entries, while `user_count` still reports the true total.
- If only membership changes matter, consider `subteam_members_changed`.
- Sent to all connections of the workspace.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
