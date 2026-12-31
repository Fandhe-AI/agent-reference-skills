---
source: https://docs.slack.dev/reference/methods/admin.users.remove
---

# admin.users.remove

Removes a user from a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.remove` |
| JavaScript (Bolt) | `app.client.admin.users.remove` |
| Python (Bolt) | `app.client.admin_users_remove` |
| Java (Bolt) | `app.client().adminUsersRemove` |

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
| `team_id` | — | yes | — | Workspace ID, e.g. `T1234`. |
| `user_id` | string | yes | — | ID of the user being removed. Example: `W12345678`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_primary_owner` | Modifying the primary owner isn't allowed. |
| `failed_to_remove_user_from_workspace` | The user could not be removed from the workspace. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_auth` | Authorizing the request failed. |
| `invalid_permissions` | Only org owners and admins may call this method. |
| `team_not_found` | No team was found for `team_id`. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so removing members is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `user_already_deleted` | The requested user is already marked deleted. |
| `user_not_found` | No such user was found. |

## Notes

- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
