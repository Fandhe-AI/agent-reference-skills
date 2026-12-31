---
source: https://docs.slack.dev/reference/events/assistant_thread_started
---

# assistant_thread_started

Fires when a user starts a new AI assistant thread.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "assistant_thread_started",
        "assistant_thread": {
            "user_id": "U123ABC456",
            "context": {
                "channel_id": "C123ABC456",
                "team_id": "T07XY8FPJ5C",
                "enterprise_id": "E480293PS82"
            },
            "channel_id": "D123ABC456",
            "thread_ts": "1729999327.187299"
        },
        "event_ts": "1715873754.429808"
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
| Required scopes | — |
| Delivered by | Events |

## Notes

- Sent when the user opens the container, with a `context` holding the viewed channel, team ID and enterprise ID. Using it is optional; before doing so, check channel access with `conversations.info`.
- For apps using the Agents messaging experience, it no longer means a DM was opened. Use `app_home_opened` with `tab="messages"` instead.
- To follow the user's movement while the container stays open, subscribe to `assistant_thread_context_changed`.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
