---
source: https://docs.slack.dev/reference/methods/admin.users.session.reset
---

# admin.users.session.reset

Wipes a user's valid sessions on all devices, leaving them signed out.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.session.reset
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.session.reset` |
| JavaScript (Bolt) | `app.client.admin.users.session.reset` |
| Python (Bolt) | `app.client.admin_users_session_reset` |
| Java (Bolt) | `app.client().adminUsersSessionReset` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.users:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user_id` | string | yes | — | ID of the user whose sessions are wiped. Example: `W12345678`. |
| `mobile_only` | boolean | no | — | Expire mobile sessions only. Default `false`. |
| `web_only` | boolean | no | — | Expire web sessions only. Default `false`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_reset_bot` | Bot users can't be reset. |
| `cannot_reset_primary_owner` | The primary owner's sessions can be reset only by the primary owner. |
| `feature_not_enabled` | This product level does not include the method. |
| `internal_error` | The request hit an internal processing error; try again. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `not_an_admin` | Limited to owners and admins of the org or compliance team. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so resetting sessions is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `unknown_method` | The method is unavailable right now. |
| `user_not_found` | Fetching the user failed. |
| `user_session_reset_failed` | Starting the session reset failed; try again. |

## Notes

- The user's Slack client also resets its local cache.
- All sessions are reset by default; `web_only` or `mobile_only` narrows this to web or mobile sessions.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
