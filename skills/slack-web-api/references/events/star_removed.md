---
source: https://docs.slack.dev/reference/events/star_removed
---

# star_removed

A member unstarred an item or removed it from saved for later.

## Signature / Usage

```jsonc
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "star_removed",
        "user": "U123ABC456",
        "item": {
            "..."
        },
        "event_ts": "1360782804.083113"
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
| Required scopes | `stars:read` |
| Delivered by | Events, RTM |

## Notes

- Sent to all connected clients of the authenticated user who removed the star.
- Corrected from the official docs: the page says it goes to users who can see the content, but `stars:read` covers only a user's own stars and `star_added` goes to the starring user alone.
- See `stars.list` for how `item` is structured.
- The example is adjusted: trailing commas in the official sample were removed. It is abridged with `...`, so it is not strict JSON.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
