---
source: https://docs.slack.dev/reference/methods/admin.users.setRegular
---

# admin.users.setRegular

Changes an existing guest, admin or owner into a regular user.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.setRegular
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.setRegular` |
| JavaScript (Bolt) | `app.client.admin.users.setRegular` |
| Python (Bolt) | `app.client.admin_users_setRegular` |
| Java (Bolt) | `app.client().adminUsersSetRegular` |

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
| `user_id` | string | yes | — | ID of the user to make a regular user. Example: `W12345678`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_primary_owner` | Modifying the primary owner isn't allowed. |
| `cannot_set_org_admin_to_regular_at_workspace_level` | An org admin can't be made regular at workspace level; change the user type at org level. |
| `cannot_set_this_guest_to_regular_at_team_level` | The guest is active on multiple workspaces and so can't become regular. |
| `failed_to_set_regular_on_workspaces` | The user became a regular org member, but the workspace owner role was not removed on at least one workspace; call again to retry. |
| `failed_to_set_user_to_regular` | The user could not be changed to a regular member. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_role_for_user` | The change is not permitted for the user's present role. |
| `inviter_email_not_verified` | To change an invited user's account type, the token's user must first verify their own email address. |
| `not_an_admin` | Access is limited to org owners and admins. |
| `not_permitted` | Your role must be higher than the target's to change another admin's or owner's account type. |
| `team_not_found` | No team was found for `team_id`. |
| `user_not_found` | The requested user was not found. |

## Notes

- Pass a workspace ID to change the role in that workspace, or an org ID to change it org-wide.
- At org level, the user is also demoted on every workspace where they are a Workspace Owner, as when demoting from the admin dashboard.
- This removes all their Workspace Owner roles, even ones held before becoming org admin or owner. Restore any you want with `admin.users.setOwner` and a workspace ID.
- `failed_to_set_regular_on_workspaces` means the org-level change worked but workspace changes failed; call again to retry.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
