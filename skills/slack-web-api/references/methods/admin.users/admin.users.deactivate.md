---
source: https://docs.slack.dev/reference/methods/admin.users.deactivate
---

# admin.users.deactivate

Deactivates a user in an Enterprise organization and in all of its workspaces.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.deactivate
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.deactivate` |
| JavaScript (Bolt) | `app.client.admin.users.deactivate` |
| Python (Bolt) | `app.client.admin_users_deactivate` |
| Java (Bolt) | `app.client().adminUsersDeactivate` |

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
| `user_id` | string | yes | — | ID of the user being deactivated. Example: `W12345678`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `deactivation_failed` | Deactivation failed. |
| `invalid_user` | The user does not exist or cannot be deactivated. |
| `restricted_action` | An org admin or owner is required to perform this action. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so deactivating members is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `user_is_team_primary_owner` | Primary owners of any workspace cannot be deactivated. |
| `user_not_found` | The user was not found or is not part of this enterprise. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
