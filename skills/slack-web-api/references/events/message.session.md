---
source: https://docs.slack.dev/reference/events/message.session
---

# message.session

Fires when a message is posted in a code channel; messages from other channels are not delivered by this subscription.

## Signature / Usage

```json
{
    "token": "one-long-verification-token",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "message",
        "channel": "C123ABC456",
        "user": "U123ABC456",
        "text": "Can you also add a test for the retry path?",
        "ts": "1355517523.000005",
        "event_ts": "1355517523.000005",
        "channel_type": "channel"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U234BCD567",
            "is_bot": true,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 1355517523
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | `channels:history`, `groups:history` |
| Delivered by | Events |

## Notes

- The app's bot user must be a member of the code channel. Slack invites it to every code channel the app creates with `agents.conversations.create`.
- Payloads match `message.channels` or `message.groups` and nothing marks them as session messages: `channel_type` is `channel` (public) or `group` (private). Subtypes such as `message_changed` arrive too.
- `message.channels` and `message.groups` subscriptions also receive code channel messages. Subscribing to both is safe because each message is delivered to an app at most once.
- DMs and group DMs are not covered. To receive only mentions of your app, use `app_mention`.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
