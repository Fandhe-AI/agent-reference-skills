---
source: https://docs.slack.dev/reference/events/team_join
---

# team_join

Someone new joined the workspace.

## Signature / Usage

```jsonc
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "team_join",
        "user": {
            ...
        }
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
| Required scopes | `users:read` |
| Delivered by | Events, RTM |

## Notes

- Sent to every workspace connection; clients can use it to refresh their member cache.
- The example is adjusted: trailing commas in the official sample were removed. It is abridged with `...`, so it is not strict JSON.
- The example is the Events API form. Over [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) only the object under `event` arrives, without the wrapper.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
