---
source: https://docs.slack.dev/reference/events/managed_app_deleted
---

# managed_app_deleted

Tells a manager app that an app it manages was deleted, so it can clean up related resources.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ACB456",
    "api_app_id": "A11111111",
    "event": {
        "type": "managed_app_deleted",
        "app_id": "A12345678",
        "event_ts": "1757550000.000100"
    },
    "type": "event_callback",
    "event_id": "Ev0123ABC456",
    "event_time": 1757550000
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Fires for deletion via `apps.manifest.delete`, app settings or a workspace admin, only while still managed: nothing arrives after `apps.disconnectManager`. Subscribe under `event_subscriptions.bot_events` in the manager app's manifest; delivery is app-level, direct to that app.
- The `event` object has only `type`, `app_id` (the deleted app) and `event_ts` (string). No name, workspace or manifest is included, and `apps.manifest.export` cannot read them afterward, so store what you need by `app_id` beforehand.
- Wrapper: `type` is `event_callback`; `api_app_id` is the manager app's ID; `event_time` is Unix seconds; `event_id` starts with `Ev` and serves to drop retry duplicates. `token` is a deprecated verification token; verify with the signing secret.
- `team_id` is the manager app's home workspace or org (where it was developed), not where the app was deleted; for an org it starts with `E`. `enterprise_id` appears only if that home is a workspace in an Enterprise Grid org.
- The wrapper omits `authed_users`, `authorizations`, `is_ext_shared_channel`, `event_context`, `context_team_id` and `context_enterprise_id`.
- The official page lists no required scope.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
