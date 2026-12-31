---
source: https://docs.slack.dev/reference/methods/tooling.tokens.rotate
---

# tooling.tokens.rotate

Trades a refresh token for a new app configuration token.

## Signature / Usage

```http
POST https://slack.com/api/tooling.tokens.rotate
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api tooling.tokens.rotate` |
| JavaScript (Bolt) | `app.client.tooling.tokens.rotate` |
| Python (Bolt) | `app.client.tooling_tokens_rotate` |
| Java (Bolt) | `app.client().toolingTokensRotate` |

Example success response:

```json
{
  "ok": true,
  "token": "xoxe.xoxp-...",
  "refresh_token": "xoxe-...",
  "team_id": "...",
  "user_id": "...",
  "iat": 1633095660,
  "exp": 1633138860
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
| `refresh_token` | string | yes | — | The `xoxe` refresh token issued with the previous app configuration token. Example: `xoxe-your-token`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | An internal error occurred. |
| `invalid_refresh_token` | The refresh token supplied is not valid. |
| `unknown_error` | A temporary error tied to a dev-only restriction. |

## Notes

- Part of the App Manifest API beta, which may change without the usual notice period.
- Configuration access and refresh tokens are personal to you; never share them.
- A configuration token expires 12 hours after it is generated, so rotate before then. The response carries a new `refresh_token` as well as the new `token`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [tooling methods](./README.md)
- [Scopes](../../scopes/README.md)
