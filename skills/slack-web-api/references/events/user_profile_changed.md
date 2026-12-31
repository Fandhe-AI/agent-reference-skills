---
source: https://docs.slack.dev/reference/events/user_profile_changed
---

# user_profile_changed

A user's profile was updated.

## Signature / Usage

```json
{
"token": "XXYYZZ",
"team_id": "T123ABC456",
"api_app_id": "A123ABC456",
"event": {
    "type": "user_profile_changed",
    "user": {
    "id": "U123ABC456",
    "team_id": "T123ABC456",
    "name": "sandraslacksalot",
    "profile": {
        "avatar_hash": "gexxxyyyzzz",
        "first_name": "Sandra",
        "last_name": "Slacksalot",
        "real_name": "Sandra Slacksalot",
        "display_name": "sandraslacksalot",
        "real_name_normalized": "Sandra Slacksalot",
        "display_name_normalized": "sandraslacksalot",
        "image_72": "https://example.com/img/72.png"
    },
    "updated": 1734567890
    },
    "cache_ts": 1734567890,
    "event_ts": "1734567890.000001"
},
"type": "event_callback",
"event_id": "Ev0123ABC456",
"event_time": 1734567890
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | `users:read` |
| Delivered by | Events, RTM |

## Notes

- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
