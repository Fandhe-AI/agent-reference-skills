---
source: https://docs.slack.dev/reference/events/tokens_revoked
---

# tokens_revoked

Some of your app's API tokens were revoked.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "TXXXXXXXX",
    "api_app_id": "AXXXXXXXXX",
    "event": {
        "type": "tokens_revoked",
        "tokens": {
            "oauth": [
                "UXXXXXXXX"
            ],
            "bot": [
                "UXXXXXXXX"
            ]
        }
    },
    "type": "event_callback",
    "event_id": "EvXXXXXXXX",
    "event_time": 1234567890
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Delivered to the app if it subscribes. `team_id` identifies the affected workspace.
- The inner event's `tokens` is a hash keyed by token type: `oauth` (user tokens from OAuth or installation, typically `xoxp-`) and `bot` (tokens of your app's bot users, `xoxb-`).
- Each key holds an array of user IDs, not token strings, so store tokens together with their user and team IDs.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
