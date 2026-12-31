---
source: https://docs.slack.dev/authentication/standardized-auth
---

# Standardized app authentication

A common Slack UI for connecting a user's third-party account to an app or agent, showing status and managing it, while your own sign-in stays in place.

## Signature / Usage

Requirements: a bot user; Event Subscriptions or Socket Mode with `user_connection` and `user_connection_status_requested`; Interactivity or Socket Mode (modal buttons arrive as `block_actions`); manifest `features.user_connections`.

```json
  "features": {
    "bot_user": {
      "display_name": "Borant"
    },
    "user_connections": {
      "is_enabled": true,
      "auth_hosts": ["accounts.example.com"]
    }
  },
```

Flow:

1. User clicks **Connect**; Slack sends `user_connection` (`subtype: connect`, `user`, `trigger_id`).
2. Call `apps.user.connection.requestAuth` with `trigger_id` and `primary_provider`; Slack opens the connect modal.
3. User clicks **Connect**; Slack opens `auth_url` in a new tab and sends `block_actions`.
4. After sign-in, call `requestAuth` again with `user_id` (no `trigger_id`) and `is_connected: true`.

```js
app.event('user_connection', async ({ event, context, client, logger }) => {
  // Standardized app authentication only sends the `connect` subtype
  if (event.subtype !== 'connect') return;
  try {
    await client.apps.user.connection.requestAuth({
      trigger_id: event.trigger_id,
      primary_provider: await buildProvider(event.user, context),
    });
  } catch (error) {
    logger.error(error);
  }
});
```

```js
app.event('user_connection_status_requested', async ({ event, client }) => {
  await client.apps.user.connection.update({
    user_id: event.user,
    status: (await isConnected(event.user)) ? 'connected' : 'disconnected',
  });
});
```

`primary_provider` for a user not yet connected:

```json
{
    "value": "borant",
    "name": {
        "type": "plain_text",
        "text": "Borant"
    },
    "description": {
        "type": "plain_text",
        "text": "Get updates from Borant in Slack."
    },
    "is_connected": false,
    "auth_url": "https://accounts.example.com/oauth/start?state=SIGNED_STATE"
}
```

## Options / Props

| SDK package | Minimum version |
| --- | --- |
| `@slack/web-api` | 8.3.0 |
| `@slack/types` | 3.3.0 |
| `slack_sdk` | 3.46.0 |
| Java Slack SDK | 1.53.0 |

| `action_id` | Handling |
| --- | --- |
| `auth_provider_connect` | With `auth_url`, only `ack` (Slack already opened it). Without it, `views.push` your own form using the `trigger_id` (expires after 3 seconds) |
| `auth_provider_disconnect` | Revoke access (Slack also opens `disconnect_url` if set), then report the new status |

The provider `value` arrives in `actions[0].value`.

| API method | Use |
| --- | --- |
| `apps.user.connection.requestAuth` | Open or refresh the modal; records `is_connected` |
| `apps.user.connection.update` | Status changes with no modal to refresh, including changes outside Slack |
| `apps.user.connection.bulkUpdate` | Up to 1,000 user IDs per call (e.g. backfill) |

## Notes

- Slack refuses to save the manifest unless both events are subscribed. In Socket Mode set `settings.socket_mode_enabled` instead of the Request URLs.
- `user_connection` is sent once, without retry. Call `requestAuth` immediately: if the modal is not open within about 3 seconds the user sees an error and a later call may fail with `expired_trigger_id`. The `trigger_id` expires after 30 seconds.
- `primary_provider` is not a block: omit `type`, `block_id`, `fallback`. Include `connected_identity` (and `connected_context`) every time when connected; Slack keeps them up to an hour and never saves them with a view. **Manage connection** sends the same `connect` event, so always pass the current state.
- `auth_url` needs a signed, single-use `state` holding the user ID and `teamId` or `enterpriseId`; start sign-in from `state`, not from an existing web session. Keep it valid until a callback uses it (the user can press **Connect** again). Slack does not time out during sign-in.
- Slack may skip the modal and open `auth_url` directly, so do not rely on a Connect action to know the user started.
- If no modal is open, `requestAuth` still records status and returns an `auth_modal_not_found` warning.
- For `user_connection_status_requested`, acknowledging is not enough: no **Connect** button appears until you call `update`. Slack asks at most once an hour per user. Report status proactively (on install, via `bulkUpdate`, or on `app_home_opened`).
- With your own overflow menu (`accessory`), Slack puts Disconnect first and it arrives on your overflow's `action_id`.
- Org-wide installs: the event's `team_id` is the org ID; use `authorizations` to find the install. For workspace installs `team_id` may not be the workspace the user is viewing (DMs). On Enterprise Grid status applies org-wide.
- One status per user per app, and one provider in the connect modal. For several accounts, publish one auth provider block per account, each with its own `value`, and report connected if any is. Per-account, org or workspace status is unsupported.
- With `oauth_config.is_enterprise_managed_auth_supported: true`, EMA enabled for the org and an org-wide install, status is `ema_configured` and no Connect button shows; combining EMA with per-user connections is unsupported.
- Marketplace apps: `auth_url` must lead to a sign-in or connection flow, not a marketing page. Enterprise Search apps use connection reporting instead.

### Local development

- `http(s)://localhost` or `http(s)://127.0.0.1` with optional port; do not add to `auth_hosts`. `0.0.0.0`, `[::1]` and `*.localhost` are rejected. Test from the machine running the server.
- Only app collaborators get localhost URLs, and only while the app is neither distributed nor Marketplace-listed; otherwise the call fails with `invalid_auth_url` or `invalid_disconnect_url`. On Enterprise Grid, test from the owning workspace.
- Localhost works in the `requestAuth` modal and in auth provider blocks in modals you open or Home tabs you publish for a collaborator; `views.update` and `views.push` reject it.

## Related

- [Enterprise-managed authorization](./enterprise-managed-authorization.md)
- [Auth provider block](https://docs.slack.dev/reference/block-kit/blocks/auth-provider-block)
- [App manifest reference](https://docs.slack.dev/reference/app-manifest)
