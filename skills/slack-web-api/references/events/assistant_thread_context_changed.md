---
source: https://docs.slack.dev/reference/events/assistant_thread_context_changed
---

# assistant_thread_context_changed

Reports that the context changed while an AI assistant thread was visible.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "assistant_thread_context_changed",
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
        "event_ts": "17298244.022142"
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

- Assistant apps get it when the user opens a new channel with the assistant container open, which lets them track the user's active context.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
