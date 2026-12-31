---
source: https://docs.slack.dev/reference/events/dnd_updated
---

# dnd_updated

Reports a change to the current user's Do Not Disturb settings.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "dnd_updated",
        "user": "U1234",
        "dnd_status": {
            "dnd_enabled": true,
            "next_dnd_start_ts": 1450387800,
            "next_dnd_end_ts": 1450423800,
            "snooze_enabled": true,
            "snooze_endtime": 1450373897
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
| Required scopes | `dnd:read` |
| Delivered by | Events, RTM |

## Notes

- Bot user subscriptions cannot receive this event.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
