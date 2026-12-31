---
source: https://docs.slack.dev/reference/events/emoji_changed
---

# emoji_changed

Reports that the workspace's custom emoji were added, removed, renamed or updated.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "emoji_changed",
        "subtype": "remove",
        "names": [
            "picard_facepalm"
        ],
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
| Required scopes | `emoji:read` |
| Delivered by | Events, RTM |

## Notes

- Every payload has `type` and `event_ts`; `subtype` is optional and determines the other fields. If it is missing or unrecognized, reload the list with `emoji.list`.
- Subtype `add`: `value` is an image URI or an `alias:` reference to an existing emoji name, as in `emoji.list`.
- Subtype `remove`: `names` is always an array of at least one name. Removing an emoji also removes its aliases.
- Subtype `rename`: carries `old_name` and `new_name`.
- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
