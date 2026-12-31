---
source: https://docs.slack.dev/reference/methods/admin.users.setExpiration
---

# admin.users.setExpiration

Sets an expiration time for a guest user.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.setExpiration
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.setExpiration` |
| JavaScript (Bolt) | `app.client.admin.users.setExpiration` |
| Python (Bolt) | `app.client.admin_users_setExpiration` |
| Java (Bolt) | `app.client().adminUsersSetExpiration` |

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
| `user_id` | string | yes | — | ID of the guest user to expire. Example: `W12345678`. |
| `expiration_ts` | integer | yes | — | Time at which the guest account is disabled, as an epoch timestamp in seconds. Example: `1234567890`. |
| `team_id` | — | no | — | Workspace ID, e.g. `T1234`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_external_guest` | Expiration can't be changed for an external huddle guest. |
| `failed_looking_up_user` | The requested user could not be found. |
| `failed_to_set_expiration` | The user's expiration could not be set. |
| `failed_to_validate_caller` | The calling token lacks permission to invite users. |
| `failed_to_validate_expiration` | The `expiration_ts` value is invalid. |
| `failed_to_validate_team` | The calling team is invalid. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_arguments` | Invalid arguments were passed. |
| `invalid_auth` | Authorization for this action failed. |
| `team_id_required_for_enterprise` | A team ID is required (Enterprise). |
| `team_not_found` | No team was found for `team_id`. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so setting a guest expiration is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `user_is_already_deleted` | The user is already deleted and disabled. |
| `user_is_deactivated` | The user has been deactivated. |
| `user_is_not_a_guest` | The given `user_id` is not a guest. |
| `user_not_found` | The user could not be found. |

## Notes

- Applies to single-channel and multi-channel guests. Expirations are processed at minutes 30 and 45 to cover all timezones; the documented example has an 11:10 am PDT setting expire at 11:30 pm PDT.
- Admin API: the `admin.*` scope comes through OAuth V2, and an Enterprise admin or Owner must install the app on the entire organization, not on a single workspace.
- An installing Org Admin or Owner needs the Channel Management role with access to both Public channels and Private channels; otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
