---
source:
  - https://docs.slack.dev/authentication
  - https://docs.slack.dev/authentication/tokens
---

# Tokens

Slack tokens carry the scopes and permissions an app has been granted; pick the type by what the app must act as.

## Signature / Usage

User token secrets: the last `-` separated section is the secret. User tokens created before August 2016 may have short secrets (6 or 10 characters rather than 32).

```
// Slack tokens created before August 2016
xoxp-111-222-333-<6-char secret>
xoxp-111-222-333-<10-char secret>

// A Slack token with a long secret
xoxp-111-222-333-<32-char secret>
```

## Options / Props

| Token | Prefix | Acts as / scope | Lifetime and source |
| --- | --- | --- | --- |
| Bot | `xoxb-` | The app's bot; not tied to a user, so it survives deactivation of the installer | Issued on install; individual scopes |
| Workflow ("just in time") | `xwfp-` | Subset of bot tokens; no user-scope actions | Expires 15 minutes after issue, or when the function step succeeds or errors (whichever is first); cannot be refreshed; revoked immediately |
| User | `xoxp-` | A workspace member; sees what that user sees, writes as that user | Issued to the installer and to users who authenticate the app |
| Configuration | — | Per user and workspace (not per app); used only with [App Manifest APIs](https://docs.slack.dev/app-manifests) | **Your App Configuration Tokens** > **Generate Token** on the app settings page |
| App-level | `xapp-` (rotating: `xoxe.xapp-`) | The app across the whole organization, e.g. [`apps.event.authorizations.list`](https://docs.slack.dev/reference/methods/apps.event.authorizations.list) | Created with the app, shown under **Basic Information**; no expiry by default |
| Service | — | Long-lived, non-rotatable user token for Slack CLI actions | Deno Slack SDK apps only; see [obtaining a service token](https://docs.slack.dev/tools/slack-cli/guides/authorizing-the-slack-cli) |

## Notes

- Token rotation is one-way: once enabled it cannot be disabled. Bot and user rotation: [token rotation](./token-rotation.md).
- Short user token secrets are still secure. A one-time move to a longer secret uses [`oauth.v2.beginShortTokenRotation`](https://docs.slack.dev/reference/methods/oauth.v2.beginshorttokenrotation) and [`oauth.v2.completeShortTokenRotation`](https://docs.slack.dev/reference/methods/oauth.v2.completeshorttokenrotation).
- A user token gets the resource scopes requested at install; for example `channels:history` allows `conversations.history` on any public channel. Configuration and service tokens are also tied to a logged-in user.

### Workflow token "borrowed visibility"

- Unlike `xoxb-` tokens, a workflow token can sometimes see private channels its bot is not in.
- It can if the bot is a member, or if both hold: the human who started the workflow (the token's `user_id`) is in the channel, and the channel is either where the workflow was tripped or one picked in the workflow's OpenForm channel picker.
- It only grants channel visibility. It does not let the bot act as a user (needs a user scope) or bypass organization policies.

### App-level token rotation

- Opt in per app in **App-Level Tokens** > **Token rotation**, or set `settings.app_level_token_rotation_enabled` to `true` in the manifest. Only granular bot apps qualify; workflow apps do not.
- Only tokens created after enabling rotate; earlier `xapp-` tokens keep working. Rotating tokens work wherever `xapp-` does, including `apps.connections.open` for Socket Mode.
- Access tokens expire 12 hours after issue; up to two can be live at once, so refresh early to keep connections open. Refresh tokens are single-use and each refresh returns a new pair.
- Access and refresh values are shown only once at creation. If lost, create a new app-level token.

### Legacy types (do not use for new apps)

| Type | Facts |
| --- | --- |
| Legacy bot | Umbrella `bot` scope; other scopes requested at install have no effect on it; `auth.revoke` does not uninstall the bot user; only for special cases such as the deprecated RTM API |
| Workspace | Legacy workspace apps fully deprecated as of August 2021 |
| Custom integration | Full scope of the creating user; prefer a single-workspace app with only needed scopes |

## Related

- [Installing via OAuth](./oauth-installation.md)
- [Token rotation](./token-rotation.md)
- [Security best practices](./security-best-practices.md)
- [Scopes reference](https://docs.slack.dev/reference/scopes)
