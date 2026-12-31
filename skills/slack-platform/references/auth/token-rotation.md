---
source: https://docs.slack.dev/authentication/using-token-rotation
---

# Token rotation

Replaces the non-expiring access token with a 12-hour access token plus a single-use refresh token (granular bot, user and app-level tokens).

## Signature / Usage

1. Turn rotation on: **OAuth & Permissions** (unpublished apps) or **Published App Settings** (Marketplace apps). It cannot be turned off afterwards.
2. Exchange each existing long-lived token once with [`oauth.v2.exchange`](https://docs.slack.dev/reference/methods/oauth.v2.exchange), using `client_id` and `client_secret` (under **Basic Information** > **App Credentials**).
3. Before `expires_in` elapses, call `oauth.v2.access` with `grant_type=refresh_token`, and persist the new `refresh_token` every time.

```bash
curl -X POST https://slack.com/api/oauth.v2.access \
  -d client_id=YOUR_CLIENT_ID \
  -d client_secret=YOUR_CLIENT_SECRET \
  -d grant_type=refresh_token \
  -d refresh_token=xoxe-your-token
```

App-level token refresh response:

```json
{
  "ok": true,
  "access_token": "xoxe.xapp-1-...",
  "token_type": "app_level",
  "expires_in": 43200,
  "refresh_token": "xoxe-1-...",
  "scope": "connections:write,authorizations:read",
  "app_id": "A0123456789"
}
```

## Options / Props

| Field / value | Meaning |
| --- | --- |
| `expires_in` | Seconds until expiry; always `43200` (12 hours) |
| `refresh_token` | Returned by exchange and refresh; `xoxe-1-` prefix |
| `access_token` | Rotating tokens carry an `xoxe.` prefix, e.g. `xoxe.xoxb-1-`, `xoxe.xoxp-1-` |
| `grant_type` | `refresh_token` for refreshes |

| SDK | Minimum version with rotation support |
| --- | --- |
| Bolt for Java | `com.slack.api:bolt-jetty:1.9.+` |
| Bolt for JavaScript | `@slack/bolt@3.5` |
| Bolt for Python | `slack-bolt>=1.7` |

Manifest setting:

```yaml
settings:
  token_rotation_enabled: true
```

## Notes

- Be ready to refresh new or migrated tokens within 12 hours; test in a development environment before enabling in production. Bolt handles rotation automatically.
- Each access token can be exchanged via `oauth.v2.exchange` only once. After the first refresh of the new short-lived credentials, the original long-lived token is expired. Do not call `auth.revoke` on it (that forces a full reinstall); use `auth.test` to confirm it stopped working.
- A used refresh token is revoked after a short grace period, so reusing the original one fails on the second refresh. Store it like an access token, not in code. An expired access token makes API calls error.
- A refresh does not immediately invalidate the current access token; use `auth.revoke` for that.
- At most 2 active tokens: refreshing repeatedly within the 12 hours revokes the oldest extra one.
- When a user token is involved, the `oauth.v2.access` response carries `expires_in` and `refresh_token` under the user entry. Only the initial response before rotation is enabled can contain refresh tokens for both bot and user at once.
- `apps.uninstall` removes the app and revokes all its tokens, with or without rotation. `auth.revoke` without rotation usually revokes the authorization (reinstall needed); with rotation it revokes just that token, events keep flowing and new tokens can still be generated in the UI.
- With PKCE, refresh tokens expire in 30 days; see [PKCE](./pkce.md).
- Source defects: the exchange response sample has a trailing comma and the user-token sample lacks a comma after `refresh_token`.

## Related

- [Token types](./tokens.md)
- [Installing via OAuth](./oauth-installation.md)
- [PKCE](./pkce.md)
- [Sign in with Slack](./sign-in-with-slack.md)
