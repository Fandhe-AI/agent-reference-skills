---
source: https://docs.slack.dev/reference/methods/openid.connect.token
---

# openid.connect.token

Trades a temporary OAuth verification code for a Sign in with Slack access token.

## Signature / Usage

```http
POST https://slack.com/api/openid.connect.token
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api openid.connect.token` |
| JavaScript (Bolt) | `app.client.openid.connect.token` |
| Python (Bolt) | `app.client.openid_connect_token` |
| Java (Bolt) | `app.client().openidConnectToken` |

Example success response:

```json
{
  "ok": true,
  "access_token": "xoxp-your-token",
  "token_type": "Bearer",
  "id_token": "eyJhbGcMjY5OTA2MzcWNrLmNvbVwvdGVhbV9p..."
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `client_id` | string | no | — | Client ID issued when the app was created. Example: `2141029472.691202649728`. |
| `client_secret` | string | no | — | Client secret issued when the app was created. Example: `e1b9e11dfcd19c1982d5de12921e17e8c`. |
| `code` | string | no | — | The `code` value received in the OAuth callback. Example: `4724469134.4644010092847.232b4e6d82c333b475fc30f5f5a341d294feb1a94392c2fd791f7ab7731a443d1a`. |
| `redirect_uri` | string | no | — | Must equal the URI submitted originally, if one was sent. Example: `http://example.com`. |
| `grant_type` | string | no | — | OAuth `grant_type` value as defined by the spec. Values: `authorization_code`, `refresh_token`. Example: `authorization_code`. |
| `refresh_token` | string | no | — | OAuth `refresh_token` value as defined by the spec. Example: `xoxe-your-token`. |
| `code_verifier` | string | no | — | PKCE code verifier (RFC 7636), required if the authorization request had a `code_challenge`. Length `43` to `128`. Example: `dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_client_secret` | The supplied `client_secret` is invalid. |
| `bad_redirect_uri` | The `redirect_uri` value differs from the one in the original request. |
| `cannot_install_an_org_installed_app` | Installing an org-installed app on a workspace isn't possible. |
| `invalid_client` | Client authentication failed because of an unknown `client_id` or wrong `client_secret`. |
| `invalid_client_id` | The `client_id` value is invalid. |
| `invalid_code` | The `code` value is invalid. |
| `invalid_grant` | The authorization code is bad, expired, or revoked, or the PKCE `code_verifier` does not match. |
| `invalid_grant_type` | The `grant_type` value is not valid. |
| `invalid_refresh_token` | The refresh token supplied is not valid. |
| `invalid_request` | A required parameter is absent or a parameter value is invalid. |
| `oauth_authorization_url_mismatch` | The OAuth flow used the wrong authorization URL; start it at `/openid/connect/authorize`. |
| `preview_feature_not_available` | This API method is not yet available to the team. |
| `unsupported_grant_type` | The endpoint does not support this `grant_type`. |
| `workspace_denied_app` | The org-installed app is denied (by the workspace or the org) for a workspace the install would add it to, so it cannot be added there. |

## Notes

- Part of Sign in with Slack, which lets your service learn about users who sign in with their Slack profile.
- `redirect_uri` is mandatory if it was sent to `/openid/connect/authorize` at the start of the flow.
- `id_token` is a standard JWT with claims `iss` (issuer), `sub` (subject), `aud` (your client ID), `exp`, `iat`, `auth_time`, `nonce` and `at_hash`.
- Check that `nonce` matches the value you passed to the authorize endpoint. A token not received by `exp` should not be trusted.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [openid methods](./README.md)
- [Scopes](../../scopes/README.md)
