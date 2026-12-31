---
source: https://docs.slack.dev/reference/methods/admin.users.setOwner
---

# admin.users.setOwner

Promotes an existing regular user or admin to workspace or org owner.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.setOwner
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.setOwner` |
| JavaScript (Bolt) | `app.client.admin.users.setOwner` |
| Python (Bolt) | `app.client.admin_users_setOwner` |
| Java (Bolt) | `app.client().adminUsersSetOwner` |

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
| `user_id` | — | yes | — | ID of the user to make an owner. Example: `W12345678`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_primary_owner` | Modifying the primary owner isn't allowed. |
| `failed_to_set_owner_on_workspaces` | The user could not be made owner on every workspace. |
| `failed_to_set_user_to_owner` | The user's role could not be changed. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_role_for_user` | This user cannot be promoted to owner. |
| `not_an_admin` | Access is limited to org owners and admins. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `not_supported` | The action is unsupported. |
| `restricted_action` | `team_id` is outside the authed org or workspace, or `user_id` is not part of it. |
| `team_not_found` | No team was found for `team_id`. |
| `user_must_be_in_workspace` | The user needs membership in at least one workspace. |
| `user_not_found` | The requested user was not found. |

## Notes

- Pass a workspace ID to change the role in that workspace, or an org ID to change it org-wide.
- An org-level conversion also makes the user a Workspace Owner on each workspace of the org they belong to. Remove those roles by calling `admin.users.setRegular` with the org ID.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
