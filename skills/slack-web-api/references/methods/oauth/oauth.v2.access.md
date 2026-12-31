---
source: https://docs.slack.dev/reference/methods/oauth.v2.access
---

# oauth.v2.access

Trades a temporary OAuth verification code for an access token in the V2 flow.

## Signature / Usage

```http
POST https://slack.com/api/oauth.v2.access
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api oauth.v2.access` |
| JavaScript (Bolt) | `app.client.oauth.v2.access` |
| Python (Bolt) | `app.client.oauth_v2_access` |
| Java (Bolt) | `app.client().oauthV2Access` |

Example success response:

```json
{
  "ok": true,
  "access_token": "xoxb-your-token",
  "token_type": "bot",
  "scope": "commands,incoming-webhook",
  "bot_user_id": "U0KRQLJ9H",
  "app_id": "A0KRD7HC3",
  "team": {
    "name": "Slack Softball Team",
    "id": "T9TK3CUKW"
  },
  "enterprise": {
    "name": "slack-sports",
    "id": "E12345678"
  },
  "authed_user": {
    "id": "U1234",
    "scope": "chat:write",
    "access_token": "xoxp-your-token",
    "token_type": "user"
  }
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
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `client_id` | string | no | — | Client ID issued at app creation. Prefer HTTP Basic authentication over sending `client_id` and `client_secret` as parameters. Example: `2141029472.691202649728`. |
| `client_secret` | string | no | — | Client secret issued at app creation. Prefer HTTP Basic authentication over sending `client_id` and `client_secret` as parameters. Example: `e1b9e11dfcd19c1982d5de12921e17e8c`. |
| `code` | string | no | — | The `code` value received in the OAuth callback. Example: `4724469134.4644010092847.232b4e6d82c333b475fc30f5f5a341d294feb1a94392c2fd791f7ab7731a443d1a`. |
| `code_verifier` | string | no | — | Original PKCE verifier from which the `code_challenge` was generated. Example: `secret12345`. |
| `redirect_uri` | string | no | — | Must equal the URI submitted originally, if one was sent. Example: `http://example.com`. |
| `grant_type` | string | no | — | OAuth `grant_type` value as defined by the spec. Example: `authorization_code`. |
| `refresh_token` | string | no | — | OAuth `refresh_token` value as defined by the spec. Example: `xoxe-your-token`. |
| `assertion` | string | no | — | JWT identity assertion used as the authorization grant. Example: `eyJhbGciOiJSUzI1NiIsInR…`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_client_secret` | An invalid `client_secret` value was passed. |
| `bad_redirect_uri` | The passed `redirect_uri` doesn't match what the original request used. |
| `cannot_install_an_org_installed_app` | The org-installed app can't be installed onto a workspace. |
| `code_expired` | The `code` expired (valid 10 minutes after the user approves the install); restart the OAuth flow. |
| `invalid_client_id` | The `client_id` supplied is invalid. |
| `invalid_code` | The supplied `code` is invalid. |
| `invalid_code_verifier` | The `code_verifier` is invalid. |
| `invalid_grant_type` | An invalid `grant_type` was supplied. |
| `invalid_refresh_token` | The refresh token supplied is not valid. |
| `no_scopes` | The request has no `scope`. |
| `oauth_authorization_url_mismatch` | The OAuth flow used the wrong authorization URL; start it at `/oauth/v2/authorize`. |
| `pkce_not_allowed` | The app may not use the PKCE flow. |
| `preview_feature_not_available` | The team in context does not have this API method yet. |
| `user_email_unverified` | Email verification is missing for the user. |
| `workspace_denied_app` | The org-installed app is denied (by the workspace or the org) for a workspace the install would add it to, so it cannot be added there. |

### Warnings

| Code | Meaning |
| --- | --- |
| `slackbot_mcp_unavailable` | Advisory warning: `mcp:connect` was granted but Slackbot is unavailable in the chosen workspace or org; installation succeeded and tokens stay valid. It does not check individual eligibility or app access, so its absence does not guarantee the app works in Slackbot. |

## Notes

- Prefer HTTP Basic auth for client ID and secret. `redirect_uri` is required if it was passed to `oauth/authorization`. Never share tokens.
- With `grant_type=refresh_token` and `refresh_token`, it refreshes a bot or user access token.
- The method's rate limit is 600 per minute.
- Org-ready apps can check `is_enterprise_install` to tell an org-wide install from a single-workspace one. GovSlack apps call `slack-gov.com` instead of `slack.com`.
- A code exchange granting the `mcp:connect` bot scope may warn `slackbot_mcp_unavailable` (in `warning` and `response_metadata.warnings`). The install still succeeds (`ok: true`) and tokens stay valid.
- That warning means Slackbot is definitely unavailable in the workspace or org. Restricted access, unclear lookups and refresh exchanges never raise it. Not seeing it is no proof that a given user is eligible or can reach your app in Slackbot. `team.info` can check availability outside OAuth.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [oauth methods](./README.md)
- [Scopes](../../scopes/README.md)
