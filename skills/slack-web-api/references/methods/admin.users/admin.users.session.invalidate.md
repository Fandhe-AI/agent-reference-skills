---
source: https://docs.slack.dev/reference/methods/admin.users.session.invalidate
---

# admin.users.session.invalidate

Revokes one session of a user on a workspace, forcing a new login.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.session.invalidate
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.session.invalidate` |
| JavaScript (Bolt) | `app.client.admin.users.session.invalidate` |
| Python (Bolt) | `app.client.admin_users_session_invalidate` |
| Java (Bolt) | `app.client().adminUsersSessionInvalidate` |

Example success response:

```json
{
  "ok": true
}
```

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
| `user_id` | — | yes | — | ID of the user who owns the session. Example: `U12345`. |
| `session_id` | integer | yes | — | ID of the session to revoke. Example: `12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_unauthorized` | The supplied token lacks permission for session revocation. |
| `cannot_invalidate_primary_owner` | A primary owner's sessions can be invalidated only by the organization's primary owner. |
| `feature_not_enabled` | The supplied token is not able to call this method. |
| `invalid_auth` | The supplied token has no access to this endpoint. |
| `not_an_admin` | The caller must be an Org Owner or Admin. |
| `session_invalidation_failed` | Invalidating the session failed. |
| `session_not_found` | The requested session could not be found. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so revoking sessions is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `unknown_method` | This method cannot currently be used. |
| `user_not_found` | No match for the requested user. |

## Notes

- Sessions on the user's other devices stay signed in. To end all of them, use `admin.users.session.reset`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
