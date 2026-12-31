---
source: https://docs.slack.dev/reference/methods/oauth.v2.beginShortTokenRotation
---

# oauth.v2.beginShortTokenRotation

Starts rotating an API token that has a short secret.

## Signature / Usage

```http
POST https://slack.com/api/oauth.v2.beginShortTokenRotation
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api oauth.v2.beginShortTokenRotation` |
| JavaScript (Bolt) | `app.client.oauth.v2.beginShortTokenRotation` |
| Python (Bolt) | `app.client.oauth_v2_beginShortTokenRotation` |
| Java (Bolt) | `app.client().oauthV2BeginShortTokenRotation` |

Example success response:

```json
{
  "ok": true,
  "new_token": "xoxp-your-token"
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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `client_id` | string | yes | — | Client ID issued at app creation; it must belong to the app that received the token being rotated. Example: `4123121235.9872358710`. |
| `client_secret` | string | yes | — | Client secret issued when the app was created. Example: `e1b9e11dfcd19c1982d5de12921e17e8c`. |
| `token` | string | yes | — | The `xoxp` token to rotate. Example: `xoxp-your-token`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_client_secret` | An invalid `client_secret` value was passed. |
| `internal_error` | The server hit an error. |
| `invalid_client_id` | `client_id` is invalid or is not the app that the rotated token was issued to. |
| `invalid_token` | The token is not valid. |
| `token_too_long` | The token is too long to be rotated. |

## Notes

- One-time upgrade of user tokens created before August 19, 2016 to a 32-character secret, finished with `oauth.v2.completeShortTokenRotation`. For periodic rotation, use token rotation instead.
- Find affected tokens by creation date or by the last `-` separated section being under 32 characters (old secrets may have 6 or 10).
- Send `token`, `client_id` and `client_secret` (from Basic Information; the app must be the one the token was issued to). The response gives `new_token`.
- `new_token` is inactive until completion, so keep the original until then. Finish within 10 minutes or start over.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [oauth methods](./README.md)
- [Scopes](../../scopes/README.md)
