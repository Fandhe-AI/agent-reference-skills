---
source: https://docs.slack.dev/reference/events/subteam_self_added
---

# subteam_self_added

You were added to an existing User Group.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "subteam_self_added",
        "subteam_id": "S0615G0KT"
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

- Clients can use it to update their local User Group list.
- Bot user subscriptions cannot receive it through the Events API.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
