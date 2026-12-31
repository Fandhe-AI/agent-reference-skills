---
source: https://docs.slack.dev/reference/methods/admin.users.session.list
---

# admin.users.session.list

Lists active login sessions in an organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.session.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.session.list` |
| JavaScript (Bolt) | `app.client.admin.users.session.list` |
| Python (Bolt) | `app.client.admin_users_session_list` |
| Java (Bolt) | `app.client().adminUsersSessionList` |

Example success response:

```json
{
  "ok": true,
  "active_sessions": [
    {
      "user_id": "U012S9M77JP",
      "team_id": "E011E2SBBFC",
      "session_id": 1112275520242,
      "recent": {
        "device_hardware": "Intel",
        "os": "OS X",
        "os_version": "10.15.7",
        "slack_client_version": "91.0.4472.77",
        "ip": "24.6.145.138"
      },
      "created": {
        "device_hardware": "Intel",
        "os": "OS X",
        "os_version": "10.15.7",
        "slack_client_version": "91.0.4472.77",
        "ip": "24.6.145.138"
      }
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.users:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | string | no | — | Workspace whose active sessions to list; requires `user_id` too. Example: `T1234`. |
| `user_id` | string | no | — | User whose active sessions to list; requires `team_id` too. Example: `U1234`. |
| `limit` | integer | no | `1000` | Maximum items to return, from 1 to 1000 inclusive. Example: `100`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_unauthorized` | The token owner isn't authorized to list sessions. |
| `bots_not_allowed` | This method doesn't list bot sessions. |
| `feature_not_enabled` | Only Enterprise customers can use this method. |
| `invalid_auth` | The supplied token has no access to this endpoint. |
| `invalid_cursor` | The supplied cursor is invalid. |
| `missing_team` | Passing `user_id` requires `team_id` as well. |
| `missing_user` | Passing `team_id` requires `user_id` as well. |
| `no_active_sessions` | There are no active sessions. |
| `not_an_admin` | The token owner is not an Org Owner or Admin. |
| `team_not_found` | Looking up the requested workspace failed. |
| `unknown_method` | This method cannot currently be used. |
| `user_not_found` | An error occurred while finding the requested user. |

## Notes

- With neither `user_id` nor `team_id`, all sessions are returned, paginated. The two must be passed together to list one user's sessions on a workspace.
- Each `active_session` has `created` (the original version) and `recent` (the latest, e.g. after a client version, OS version or IP change). `recent` is absent if nothing changed since creation.
- Both objects hold `device_hardware`, `os`, `os_version`, `slack_client_version` (if available) and `ip`.
- Listed sessions can be revoked one at a time with `admin.users.session.invalidate`, or all of a user's with `admin.users.session.reset`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
