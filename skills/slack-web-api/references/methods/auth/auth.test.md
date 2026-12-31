---
source: https://docs.slack.dev/reference/methods/auth.test
---

# auth.test

Checks authentication and returns the identity behind the token.

## Signature / Usage

```http
POST https://slack.com/api/auth.test
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api auth.test` |
| JavaScript (Bolt) | `app.client.auth.test` |
| Python (Bolt) | `app.client.auth_test` |
| Java (Bolt) | `app.client().authTest` |

Example success response:

```json
{
  "ok": true,
  "url": "https://subarachnoid.slack.com/",
  "team": "Subarachnoid Workspace",
  "user": "grace",
  "team_id": "T12345678",
  "user_id": "W12345678"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | An internal error was detected. |
| `invalid_auth` | The method was called using invalid credentials. |

## Notes

- Works for user and bot tokens, and can serve as a test that Slack API authentication functions.
- For a team in an Enterprise organization, the response also includes `enterprise_id`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [auth methods](./README.md)
- [Scopes](../../scopes/README.md)
