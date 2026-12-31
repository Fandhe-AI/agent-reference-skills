---
source: https://docs.slack.dev/reference/methods/admin.users.assign
---

# admin.users.assign

Assigns an Enterprise user to a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.assign
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.assign` |
| JavaScript (Bolt) | `app.client.admin.users.assign` |
| Python (Bolt) | `app.client.admin_users_assign` |
| Java (Bolt) | `app.client().adminUsersAssign` |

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
| `user_id` | — | yes | — | ID of the user being added. |
| `is_restricted` | boolean | no | — | Set to add the user as a guest. Example: `true`. |
| `is_ultra_restricted` | boolean | no | — | Set to add the user as a single-channel guest. Example: `true`. |
| `channel_ids` | string | no | — | Comma-separated channel IDs to add the user to in the new workspace. Example: `C123,C3456`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_channel_for_ura` | With `is_ultra_restricted` true, `channel_ids` must name exactly one channel that the single-channel guest can join. |
| `invalid_role_for_user` | The requested status conflicts with the role the user holds on another workspace. |
| `invited_user_not_created` | Creating the invited user failed. |
| `invited_user_not_reactivated` | Reactivating the invited user failed. |
| `inviter_email_not_verified` | To add a still-invited user to a workspace, the token's user must first verify their own email address. |
| `invitor_cannot_see_channel` | The inviter is not a member of one or more of the channels the user was to be added to. |
| `not_an_admin` | The caller was not an admin. |
| `team_not_found` | No team was found for `team_id`. |
| `too_many_channels` | The request would add the user to more channels than permitted. |
| `user_already_team_member` | The user is already active on that team. |
| `user_cannot_be_added_to_workspace` | The user's account type or the workspace configuration prevents adding them to this workspace. |
| `user_is_bot` | The user is an app bot; this API works only for humans. |
| `user_not_found` | No user matches `user_id`. |

## Notes

- Users who never belonged to the workspace are added; those who left or were removed are reinstated.
- A workspace-level user deactivated at the org level gets reactivated at both workspace and org level.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
