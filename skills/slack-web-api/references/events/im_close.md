---
source: https://docs.slack.dev/reference/events/im_close
---

# im_close

Fires on all of a user's connections when that user closes a direct message channel.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "im_close",
        "user": "U024BE7LH",
        "channel": "D024BE91L"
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
| Required scopes | `im:read` |
| Delivered by | Events, RTM |

## Notes

- The example is adjusted: trailing commas in the official sample were removed.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
