---
source: https://docs.slack.dev/reference/methods/oauth.v2.exchange
---

# oauth.v2.exchange

Swaps a legacy access token for an expiring access token plus a refresh token.

## Signature / Usage

```http
POST https://slack.com/api/oauth.v2.exchange
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api oauth.v2.exchange` |
| JavaScript (Bolt) | `app.client.oauth.v2.exchange` |
| Python (Bolt) | `app.client.oauth_v2_exchange` |
| Java (Bolt) | `app.client().oauthV2Exchange` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `client_id` | string | yes | — | Client ID issued when the app was created. Example: `4123121235.9872358710`. |
| `client_secret` | string | yes | — | Client secret issued when the app was created. Example: `e1b9e11dfcd19c1982d5de12921e17e8c`. |
| `token` | string | yes | — | Legacy `xoxb` or `xoxp` token to migrate to token rotation. Example: `xoxp-your-token`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `authorization_not_found` | The token's underlying authorization is invalid or has been revoked. |
| `bad_client_secret` | An invalid `client_secret` value was passed. |
| `internal_error` | The server hit an error. |
| `invalid_client_id` | The `client_id` supplied is invalid. |
| `invalid_token` | This legacy token cannot be exchanged for a new token credential pair. |
| `token_already_exchanged` | The token was already swapped for a pair of token credentials. |
| `token_rotation_not_enabled` | Token rotation is not enabled for the app. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [oauth methods](./README.md)
- [Scopes](../../scopes/README.md)
