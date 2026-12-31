---
source: https://docs.slack.dev/reference/methods/admin.users.session.resetBulk
---

# admin.users.session.resetBulk

Queues an asynchronous job that wipes all valid sessions on every device for a list of users.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.session.resetBulk
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.session.resetBulk` |
| JavaScript (Bolt) | `app.client.admin.users.session.resetBulk` |
| Python (Bolt) | `app.client.admin_users_session_resetBulk` |
| Java (Bolt) | `app.client().adminUsersSessionResetBulk` |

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
| `user_ids` | array | yes | — | User IDs whose sessions to wipe; minimum `1`, maximum `1000`. Example: `["W12345678", "W98765432"]`. |
| `mobile_only` | boolean | no | — | Expire mobile sessions only. Default `false`. |
| `web_only` | boolean | no | — | Expire web sessions only. Default `false`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_reset_bot` | Bot users can't be reset. |
| `cannot_reset_primary_owner` | The primary owner's sessions can be reset only by the primary owner. |
| `failed_for_some_users` | Sessions of some user IDs could not be invalidated; details are in extended comments. |
| `feature_not_enabled` | This product level does not include the method. |
| `internal_error` | The request hit an internal processing error; try again. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `not_an_admin` | Limited to owners and admins of the org or compliance team. |
| `restricted_action` | The action is restricted. |
| `session_reset_not_allowed` | A primary owner's sessions can be reset only by the primary owner. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so resetting sessions is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `unknown_method` | The method is unavailable right now. |
| `user_not_found` | Fetching the user failed. |
| `user_session_reset_failed` | Starting the session reset failed; try again. |

## Notes

- A successful `ok` response only confirms that the job was queued, not that any reset has finished.
- Affected users are signed out and their Slack clients reset the local cache.
- All sessions are reset by default; use `web_only` or `mobile_only` to limit the job to web or mobile sessions.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
