---
source: https://docs.slack.dev/reference/events/app_mention
---

# app_mention

Delivers only the messages that directly mention your app or bot user.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "app_mention",
        "user": "U061F7AUR",
        "text": "<@U0LAN0Z89> is it everything a river should be?",
        "ts": "1515449522.000016",
        "channel": "C123ABC456",
        "event_ts": "1515449522000016"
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
| Required scopes | `app_mentions:read` |
| Delivered by | Events |

## Notes

- Requires a configured, installed bot user. It is not a `message` event like the `message.*` types, though its content can be handled similarly.
- A user who mentions an app absent from the conversation can invite it, and the inciting message then arrives as `app_mention`. Without an invite, nothing is sent.
- Invite-triggered and ordinary in-channel mentions share the same payload shape. Track channel membership separately, e.g. with `member_joined_channel`.
- Direct messages to the app never trigger it, even with a mention or when sent by another app; subscribe to `message.im` for those.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
