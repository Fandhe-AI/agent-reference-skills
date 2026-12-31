---
source: https://docs.slack.dev/reference/methods/oauth.access
---

# oauth.access

Trades a temporary OAuth verification code for an access token (legacy).

## Signature / Usage

```http
POST https://slack.com/api/oauth.access
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api oauth.access` |
| JavaScript (Bolt) | `app.client.oauth.access` |
| Python (Bolt) | `app.client.oauth_access` |
| Java (Bolt) | `app.client().oauthAccess` |

Example success response:

```json
{
  "ok": true,
  "access_token": "xoxa-your-token",
  "token_type": "app",
  "app_id": "A012345678",
  "app_user_id": "U0NKHRW57",
  "team_name": "Subarachnoid Workspace",
  "team_id": "T061EG9R6",
  "enterprise_id": null,
  "authorizing_user": {
    "user_id": "U061F7AUR",
    "app_home": "D0PNCRP9N"
  },
  "installer_user": {
    "user_id": "U061F7AUR",
    "app_home": "D0PNCRP9N"
  },
  "scopes": {
    "app_home": [
      "chat:write",
      "im:history",
      "im:read"
    ],
    "team": [],
    "channel": [
      "channels:history",
      "channels:read",
      "chat:write"
    ],
    "group": [
      "chat:write"
    ],
    "mpim": [
      "chat:write"
    ],
    "im": [
      "chat:write"
    ],
    "user": []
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
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `client_id` | string | no | — | Client ID issued at app creation. Prefer HTTP Basic authentication over sending `client_id` and `client_secret` as parameters. Example: `2141029472.691202649728`. |
| `client_secret` | string | no | — | Client secret issued at app creation. Prefer HTTP Basic authentication over sending `client_id` and `client_secret` as parameters. Example: `e1b9e11dfcd19c1982d5de12921e17e8c`. |
| `code` | string | no | — | The `code` value received in the OAuth callback. Example: `4724469134.4644010092847.232b4e6d82c333b475fc30f5f5a341d294feb1a94392c2fd791f7ab7731a443d1a`. |
| `redirect_uri` | string | no | — | Must equal the URI submitted originally, if one was sent. Example: `http://example.com`. |
| `single_channel` | boolean | no | `false` | Ask the user to add the app to just one channel. Works only for legacy workspace apps. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_client_secret` | An invalid `client_secret` value was passed. |
| `bad_redirect_uri` | The passed `redirect_uri` doesn't match what the original request used. |
| `code_already_used` | This `code` has been exchanged before. |
| `internal_error` | App installation hit an error. |
| `invalid_client_id` | The `client_id` supplied is invalid. |
| `invalid_code` | The supplied `code` is invalid. |
| `invalid_token` | The refresh token is not valid. |
| `missing_resource` | The permission resource is missing. |
| `oauth_authorization_url_mismatch` | The OAuth flow used the wrong authorization URL; start it at `/oauth/authorize`. |
| `ratelimited` | Requests were sent too rapidly one after another. |
| `user_email_unverified` | The user's email has not been verified. |

## Notes

- Legacy method for classic apps only; apps with granular permissions use `oauth.v2.access`. This is step three of the OAuth flow.
- Send client ID and secret via HTTP Basic auth (RFC 6749) rather than as parameters where possible, and never share tokens.
- `redirect_uri` becomes required if it was passed to `oauth/authorization` in step one.
- The response shape depends on requested scopes and app type: with `bot` scope the bot token is returned separately from the user token, and legacy workspace apps get a very different response.
- `enterprise_id` is `null` unless the installing team belongs to an enterprise.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [oauth methods](./README.md)
- [Scopes](../../scopes/README.md)
