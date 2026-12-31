---
source: https://docs.slack.dev/reference/methods/admin.usergroups.addUsers
---

# admin.usergroups.addUsers

Adds members to an existing org usergroup.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.addUsers
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.addUsers` |
| JavaScript (Bolt) | `app.client.admin.usergroups.addUsers` |
| Python (Bolt) | `app.client.admin_usergroups_addUsers` |
| Java (Bolt) | `app.client().adminUsergroupsAddUsers` |

Example success response:

```json
{
  "ok": true,
  "invalid_users": [
    {
      "user_id": "U222BBB222",
      "reason": "guest_user"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.usergroups:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `id` | string | yes | — | Usergroup receiving the users. Example: `S0123ABC456`. |
| `users` | array | yes | — | Encoded user IDs, as a JSON array or comma-separated string; at most `15000`. Example: `U1111AAA111,U222BBB222`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_role_admin` | The user lacks permission to change the roles admin role. |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `invalid_auth` | The given workspace does not belong to this organization. |
| `invalid_usergroup` | No usergroup has the given ID. |
| `invalid_users` | At least one user cannot be added to the usergroup. |
| `member_count_would_exceed_visible_limit` | The usergroup is visible and this would push its member count over the limit. |
| `not_an_admin` | Restricted to admins and owners of an Enterprise+ workspace. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The caller cannot modify the usergroup, its membership is IdP-managed (change it via SCIM only), or it is @admins or @owners, whose members follow workspace roles. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |
| `user_not_found` | Some supplied users are invalid or not organization members. |

## Notes

- Limited to Enterprise Grid organizations and Enterprise+ workspaces that have Admin API access.
- Users who could not be added come back in `invalid_users`; the field is absent when all were added.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
