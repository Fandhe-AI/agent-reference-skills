---
source:
  - https://docs.slack.dev/authentication/installing-with-oauth
  - https://docs.slack.dev/authentication/authorizing-with-postman
---

# Installing via OAuth (v2 authorization code flow)

Install a Slack app in three steps: redirect with requested scopes, wait for approval, then exchange the temporary code for a token.

## Signature / Usage

Authorize URL, with bot scopes in `scope` and user scopes in `user_scope` (comma-separated):

```
https://slack.com/oauth/v2/authorize?scope=incoming-webhook&user_scope=search%3Aread&client_id=33336676.569200954261
```

Exchange the code with [`oauth.v2.access`](https://docs.slack.dev/reference/methods/oauth.v2.access):

```
curl -F code=1234 -F client_id=3336676.569200954261 -F client_secret=ABCDEFGH https://slack.com/api/oauth.v2.access
```

The values are samples. Command arguments can appear in process lists and shell history; the method page recommends HTTP Basic authentication for the client credentials.

The response (bot access token omitted here) includes:

```json
    "token_type": "bot",
    "scope": "commands,incoming-webhook",
    "bot_user_id": "U0KRQLJ9H",
    "app_id": "A0KRD7HC3",
```

User tokens, when `user_scope` was requested, are under `authed_user`:

```json
    "authed_user": {
        "id": "U1234",
        "scope": "chat:write",
        "access_token": "xoxp-your-token",
        "token_type": "user"
    }
```

## Options / Props

| Parameter | Description |
| --- | --- |
| `client_id` | From **App Management** |
| `scope` | Bot scopes, comma-separated, e.g. `incoming-webhook,commands` |
| `user_scope` | User scopes, instead of or in addition to `scope` |
| `redirect_uri` | HTTPS; must match, or be a subdirectory of, a configured Redirect URL |
| `state` | Verify it on return; a mismatch means the authorization is forged |
| `team` | Optional workspace or org hint |

| Endpoint | Use |
| --- | --- |
| `https://slack.com/oauth/v2/authorize` | Standard install |
| `https://slack-gov.com/oauth/v2/authorize` | GovSlack apps |
| `https://slack.com/oauth/v2_user/authorize` | User-only flow, exchanged with `oauth.v2.user.access` |

| Error | Cause |
| --- | --- |
| `bad_redirect_uri` | Multiple redirect URL values configured and the values do not match |
| `invalid_scope` | Unknown scope, or conflicting scopes (e.g. SIWS user scopes mixed with others) |
| `invalid_team_for_non_distributed_app` | Undistributed app installed on a workspace other than its own |
| `scope_not_allowed_on_enterprise` | Org install requesting a scope that is not org-compatible (the list contains `bot`) |
| `unapproved_scope` | Published app requesting scopes still in review or never submitted |

## Notes

- The temporary `code` expires after ten minutes.
- SIWS user scopes cannot share a flow with other scopes; request each set separately. See [Sign in with Slack](./sign-in-with-slack.md).
- Scopes are additive across installs and repeat authorizations. A token's scopes cannot be reduced without revoking it. Classic apps also get `identify` automatically.
- Each Web API response has an `x-oauth-scopes` header listing the calling token's scopes.
- Without token rotation, OAuth tokens do not expire. Revocation happens when an owner fully uninstalls, a user removes their configuration, or the authorizing user is deactivated.

### Redirect URL rules

```
REDIRECT_URL: https://example.com/path

GOOD redirect_uri: https://example.com/path
GOOD: https://example.com/path/subdir/other
BAD:  http://example.com/bar
BAD:  http://example.com/
BAD:  http://example.com:8080/path
BAD:  http://oauth.example.com:8080/path
BAD:  http://example.org
```

- A Redirect URL cannot contain `#`. It can be configured under **OAuth & Permissions**.
- With several Redirect URLs, send `redirect_uri` in both steps with one value, else `bad_redirect_uri`; whenever authorize received it, repeat it to `oauth.v2.access`. If omitted, the first configured URL is used. The source spells it `redirect_url` in one sentence.

### The `team` parameter

- Treat it as a hint. Omitted: Slack picks a compatible org or workspace from existing sessions or asks for sign-in; the user can switch on the authorize screen.
- Signed in elsewhere: `team` is dropped silently. Not signed in: kept through sign-in, but dropped if the user signs in to another workspace.
- An org ID (`E0123456789`) requests an org-level install; upgrading from per-workspace installs may need an Org Owner or Admin.
- Undistributed app without org-wide support: only its owning workspace. Created in an org that supports org-wide install: any workspace in that org.
- Confirm the result from the `oauth.v2.access` response: `team.id` for workspace installs (`team` is `null` when `is_enterprise_install` is `true`); `enterprise.id` and `is_enterprise_install` for org installs.

### Optional scopes

Mark scopes optional in app settings (uncheck) or with `bot_optional` / `user_optional` in the manifest. Optional scopes must also appear in `bot` / `user`.

```yaml
oauth_config:
  scopes:
    bot:
      - commands
      - chat:write
    bot_optional:
      - chat:write
```

- Users choose from the optional scopes the admin pre-approved. Apps must use all scopes they request and degrade gracefully: handle `missing_scope`, store the granted scopes from the response, and gate features on them.

### User-only flow

```
https://slack.com/oauth/v2_user/authorize?client_id=YOUR_CLIENT_ID&scope=chat:write,channels:history
```

- [`oauth.v2.user.access`](https://docs.slack.dev/reference/methods/oauth.v2.user.access) is OAuth 2.0 RFC compliant and issues a user token by default; use it when only user tokens are needed or for MCP integrations from desktop IDE clients.
- `oauth.v2.access` can issue bot, user or both. Prefer it unless the client cannot send `scope` and `scope_user` in one request (the source writes `scope_user`; elsewhere the parameter is `user_scope`).

### Sending and revoking tokens

`Authorization: Bearer` (case-sensitive) is preferred and required for `application/json` writes; a `token` field in an `application/x-www-form-urlencoded` POST body also works.

```no-highlight
GET /api/conversations.list?limit=50
Authorization: Bearer xoxb-your-token
```

[`auth.revoke`](https://docs.slack.dev/reference/methods/auth.revoke) stops the bot token and removes the bot user, its incoming webhooks, and its slash commands (unless a user token of the app holds `commands`). With no user tokens left, the app appears uninstalled.

### Enterprise customers

After the code exchange, call `team.info` and `users.info` and compare the workspace domain with the customer's expected corporate domain, so personal accounts are not linked to corporate data.

### Getting a token with Postman (one-off testing)

- Add `https://oauth.pstmn.io/v1/browser-callback` to Redirect URLs, and at least one bot scope (needed to get a bot user).
- Postman OAuth 2.0 settings: grant type authorization code; auth URL `https://slack.com/oauth/v2/authorize`; token URL `https://slack.com/api/oauth.v2.access`; send client credentials in the body; add the token in request headers. The result starts with `xoxb-`.
- User token: append `?user_scope=chat:write,admin` to the auth URL, copy `authed_user.access_token` (`xoxp-`) from Manage Access Tokens, and paste it into **Access Token**.
- Org-level scopes (`admin.*`, `auditlogs:read`) require public distribution first.

## Related

- [Token types](./tokens.md)
- [Token rotation](./token-rotation.md)
- [PKCE](./pkce.md)
