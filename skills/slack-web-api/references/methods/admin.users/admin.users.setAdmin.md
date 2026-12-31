---
source: https://docs.slack.dev/reference/methods/admin.users.setAdmin
---

# admin.users.setAdmin

Promotes an existing regular user or owner to workspace or org admin.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.setAdmin
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.setAdmin` |
| JavaScript (Bolt) | `app.client.admin.users.setAdmin` |
| Python (Bolt) | `app.client.admin_users_setAdmin` |
| Java (Bolt) | `app.client().adminUsersSetAdmin` |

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
| `team_id` | — | yes | — | Workspace or organization ID. Example: `T12345678`. |
| `user_id` | string | yes | — | ID of the user to make an admin. Example: `W12345678`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_primary_owner` | Modifying the primary owner isn't allowed. |
| `failed_to_set_admin_on_workspaces` | The user could not be made admin on every workspace. |
| `failed_to_set_user_to_admin` | Making the user an admin failed. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_permissions` | Only org owners and admins may call this method. |
| `invalid_role_for_user` | This user cannot be promoted to admin. |
| `not_an_admin` | Access is limited to org owners and admins. |
| `team_not_found` | No team was found for `team_id`. |
| `user_not_found` | No such user was found. |

## Notes

- Pass a workspace ID to change the role in that workspace, or an org ID to change it org-wide.
- An org-level conversion also makes the user a Workspace Owner on each workspace of the org they belong to. Remove those roles by calling `admin.users.setRegular` with the org ID.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
