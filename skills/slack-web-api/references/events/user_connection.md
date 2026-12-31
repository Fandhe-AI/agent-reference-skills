---
source: https://docs.slack.dev/reference/events/user_connection
---

# user_connection

A user asked to connect or disconnect their account with your app.

## Signature / Usage

```json
{
    "token": "P1GEyKehpM8yI998PLwq0P66",
    "team_id": "E012A3BC4DE",
    "api_app_id": "A012ABC34DE",
    "event": {
        "type": "user_connection",
        "subtype": "connect",
        "user": "U012A3BC4DE",
        "trigger_id": "1293638028594.1249184885746.0d121a0e01d2e7a795ecc7a62880a406",
        "event_ts": "1764264284.841251"
    },
    "type": "event_callback",
    "event_id": "Ev012A3BCDEF",
    "event_time": 1764264284,
    "authorizations": [
        {
            "enterprise_id": "E012A3BC4DE",
            "team_id": null,
            "user_id": "U045D6EF7GH",
            "is_bot": true,
            "is_enterprise_install": true
        }
    ],
    "is_ext_shared_channel": false
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- `subtype` is `connect` or `disconnect`; `user` is the requester, `event_ts` the send time. `trigger_id` (`connect` only) is single-use and opens a modal.
- Under standardized app authentication (`features.user_connections.is_enabled` true), `connect` arrives on **Connect** or **Manage connection** and is never retried. Its `trigger_id` is accepted solely by `apps.user.connection.requestAuth`, so call that at once: the ID lasts 30 seconds, an error shows if no modal opens in roughly 3 seconds, and late calls may return `expired_trigger_id`.
- Enterprise Search connection reporting: gets `connect` or `disconnect`, failed deliveries are retried, and `trigger_id` should open a modal guiding the connection flow. No `authorizations` field.
- Standardized auth events include `authorizations` (your app's bot user on the install). Org-wide installs: `team_id` is the org ID (`E...`), clicked workspace unknown, so find the install via `authorizations`. Workspace installs: from a DM, `team_id` may be another of the user's workspaces.
- `disconnect` goes only to Enterprise Search apps. Under standardized auth, **Disconnect** instead sends a `block_actions` payload with `action_id` `auth_provider_disconnect`.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
