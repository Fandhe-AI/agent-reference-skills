---
source: https://docs.slack.dev/reference/methods/oauth.v2.completeShortTokenRotation
---

# oauth.v2.completeShortTokenRotation

Completes the rotation of an API token that has a short secret.

## Signature / Usage

```http
POST https://slack.com/api/oauth.v2.completeShortTokenRotation
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api oauth.v2.completeShortTokenRotation` |
| JavaScript (Bolt) | `app.client.oauth.v2.completeShortTokenRotation` |
| Python (Bolt) | `app.client.oauth_v2_completeShortTokenRotation` |
| Java (Bolt) | `app.client().oauthV2CompleteShortTokenRotation` |

Example success response:

```json
{
  "ok": true,
  "token": "xoxp-your-token"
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
| `token` | string | yes | — | Original short `xoxp` token, the one given to `oauth.v2.beginShortTokenRotation`. It authenticates the request. Example: `xoxp-your-token`. |
| `new_token` | string | yes | — | New `xoxp` token that `oauth.v2.beginShortTokenRotation` returned. Example: `xoxp-your-token`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_client_secret` | An invalid `client_secret` value was passed. |
| `internal_error` | The server hit an error. |
| `invalid_client_id` | `client_id` is invalid or is not the app that the rotated token was issued to. |
| `invalid_token` | The token is not valid. |
| `rotation_not_found` | No pending rotation exists for the token; call `oauth.v2.beginShortTokenRotation` first, or the earlier one may have expired. |
| `token_too_long` | The token is too long to be rotated. |

## Notes

- Second step after `oauth.v2.beginShortTokenRotation`, a one-time upgrade for user tokens created before August 19, 2016 to a 32-character secret.
- Put the original token in the `Authorization` header and send `new_token` with the same `client_id` and `client_secret`.
- Must happen within 10 minutes of the begin call, otherwise restart.
- On success the original is invalidated and the new token, identical apart from the longer secret, goes live; it is echoed in `token`.
- If the call does not succeed, the rotation may be incomplete: run `auth.test` with both tokens to see which works. After success, verify with `auth.test` and store the new token.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [oauth methods](./README.md)
- [Scopes](../../scopes/README.md)
