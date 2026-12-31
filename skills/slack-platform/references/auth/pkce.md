---
source: https://docs.slack.dev/authentication/using-pkce
---

# PKCE

Optional OAuth extension (RFC 7636) that lets public clients such as desktop and mobile apps run the flow without a client secret.

## Signature / Usage

1. Before starting, create a `code_verifier` secret in memory.
2. Derive `code_challenge` as its SHA-256 hash (the only supported method).
3. Send the authorize URL with `code_challenge` and `code_challenge_method=S256`:

Adapted (not in the official docs): `code_challenge` is replaced with the page's own URL-safe Base64 value.

```
 https://slack.com/oauth/v2/authorize?client_id=123.456&scope=&user_scope=chat:write&code_challenge=ldMBaaWcQYtSATMV_IG8mf3wp7A6EW80arYoSW80ntU&code_challenge_method=S256&redirect_uri=myURI
```

4. After consent, Slack redirects with a temporary code.
5. Call `oauth.v2.access` with the code and `code_verifier`, without `client_secret`.
6. Slack checks the verifier against the earlier challenge and returns access and refresh tokens.

Refresh sends no PKCE parameters:

```
POST oauth.v2.access grant_type=refresh_token refresh_token=xoxe-your-token client_id=123.456
```

## Options / Props

| Parameter | Value |
| --- | --- |
| `code_verifier` | Client-generated secret, e.g. `secretpassword` |
| `code_challenge_method` | Must be `S256` |
| `code_challenge` | URL-safe Base64 (RFC 4648 §5) SHA-256 of the verifier, e.g. `ldMBaaWcQYtSATMV_IG8mf3wp7A6EW80arYoSW80ntU` |

Manifest (`pkce_enabled` under `oauth_config`):

```yaml
oauth_config:
  redirect_urls:
    - myapp://oauth
  scopes:
    user:
      - chat:write
  pkce_enabled: true
settings:
  org_deploy_enabled: false
  socket_mode_enabled: false
  token_rotation_enabled: true
```

## Notes

- Enabling PKCE makes the app a public client. This is one-way; only Slack support can disable it.
- Custom URI scheme redirects (e.g. `myapp://auth`) require PKCE, and Slack rejects them without it. They always yield rotating tokens, even with the rotation setting off.
- With PKCE enabled, all refresh tokens expire in 30 days instead of never. Enable the rotation setting to also rotate tokens for web-based auth.
- Once enabled, PKCE arguments may be used on any OAuth request, and are mandatory for custom schemes.
- Desktop redirects cannot request bot scopes, and refreshing those tokens needs no `client_secret`. Desktop redirects are custom URI schemes, plus `localhost` redirects for apps that have opted into PKCE (never opted in: treated as server redirects).
- Where to enable: **OAuth & Permissions** for non-directory apps; **Published App Settings** for directory apps, where the change applies to production immediately with no review.
- Corrected from the official docs: the authorize URL example carries the hex digest of `secretpassword`; RFC 7636 and the page's example values require URL-safe Base64.
- The example URL has no `state`; send one and compare it on return, as in [Installing via OAuth](./oauth-installation.md).

## Related

- [Installing via OAuth](./oauth-installation.md)
- [Token rotation](./token-rotation.md)
