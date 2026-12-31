---
source: https://docs.slack.dev/reference/methods/admin.users.invite
---

# admin.users.invite

Invites a person to a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.invite
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.invite` |
| JavaScript (Bolt) | `app.client.admin.users.invite` |
| Python (Bolt) | `app.client.admin_users_invite` |
| Java (Bolt) | `app.client().adminUsersInvite` |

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
| `email` | string | yes | — | Email address of the invitee. Example: `joe@email.com`. |
| `channel_ids` | string | yes | — | Comma-separated `channel_id` values the user will join; at least one is required. Example: `C1A2B3C4D,C26Z25Y24`. |
| `custom_message` | string | no | — | Optional message included in the invitation email. Example: `Come and join our team!`. |
| `real_name` | string | no | — | User's full name. Example: `{"full_name":"Joe Smith"}`. |
| `resend` | boolean | no | — | Permits resending later if the user has not signed up. Resends are possible only in the UI and have no expiration. Default `false`. Example: `true`. |
| `is_restricted` | boolean | no | — | Whether the invitee is a multi-channel guest. Default `false`. |
| `is_ultra_restricted` | boolean | no | — | Whether the invitee is a single-channel guest. Default `false`. |
| `guest_expiration_ts` | string | no | — | Time at which the guest account is disabled. Send it only for guest invites that should expire on a set date. Example: `0123456789.012345`. |
| `email_password_policy_enabled` | boolean | no | — | Lets the invited user sign in with email and password. Available only for Enterprise org teams through admin invite. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_in_team` | The user already belongs to the team. |
| `already_in_team_invited_user` | An invitation to the team was already sent to this user. |
| `failed_looking_up_user` | The requested user could not be found. |
| `failed_to_send_invite` | The invite could not be sent. |
| `failed_to_validate_caller` | The calling token lacks permission to invite users. |
| `failed_to_validate_channels` | The `channel_ids` value is invalid. |
| `failed_to_validate_custom_message` | The `extra_message` value is invalid. |
| `failed_to_validate_expiration` | The `expiration_ts` value is invalid. |
| `failed_to_validate_team` | The calling team is invalid. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_email` | The email address is not valid. |
| `inviter_email_not_verified` | The token's user must verify their own email before sending invites, since invite emails show that address as theirs. |
| `not_an_admin` | The user token lacks admin privileges. |
| `team_not_found` | No team was found for `team_id`. |
| `user_disabled` | This user is disabled. |

## Notes

- A workspace-level user deactivated at the org level gets reactivated at both workspace and org level.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
