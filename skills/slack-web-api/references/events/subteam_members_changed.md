---
source: https://docs.slack.dev/reference/events/subteam_members_changed
---

# subteam_members_changed

Users were added to or removed from an existing User Group.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "subteam_members_changed",
        "subteam_id": "S123ABC456",
        "team_id": "T060RNRCH",
        "date_previous_update": 1446670362,
        "date_update": 1492906952,
        "added_users": [
            "U060RNRCZ",
            "U060ULRC0",
            "U061309JM"
        ],
        "added_users_count": "3",
        "removed_users": [
            "U06129G2V"
        ],
        "removed_users_count": "1"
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
| Required scopes | `usergroups:read` |
| Delivered by | Events, RTM |

## Notes

- Carries only the delta of added and removed members, not a snapshot of the group as `subteam_updated` does.
- Timestamp information lets clients detect that their user list is out of sync.
- Sent to all connections of the workspace.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
