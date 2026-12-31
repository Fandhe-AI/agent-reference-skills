---
source: https://docs.slack.dev/reference/events/message.app_home
---

# message.app_home

Fires when a user messages an app through the DM-like App Home interface.

## Signature / Usage

```json
{
    "token": "one-long-verification-token",
    "team_id": "T012345678",
    "api_app_id": "A0PNCHHK2",
    "event": {
        "type": "message",
        "user": "U012345ABCD",
        "text": "How many cats did we herd yesterday?",
        "ts": "1525215129.000001",
        "channel": "D0PNCRP9N",
        "event_ts": "1525215129.000001",
        "channel_type": "app_home"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "enterprise_id": "E123ABC456",
            "user_id": "U012345ABCD",
            "team_id": "T012345678",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev0PV52K25",
    "event_time": 1525215129
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- This event belongs to the App Home of the now defunct workspace apps. Conventional apps with a bot user can treat 1:1 DMs as an app home by subscribing to `app_home_opened` and `message.im`.
- Recognize these messages by `channel_type` set to `app_home` inside `event`.
- The App Home with the installing user is set up automatically on install; other workspace members can open their own with the app at any time.
- Semantics resemble the core `message` event.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
