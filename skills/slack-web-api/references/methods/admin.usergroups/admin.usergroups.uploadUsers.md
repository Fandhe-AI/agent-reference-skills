---
source: https://docs.slack.dev/reference/methods/admin.usergroups.uploadUsers
---

# admin.usergroups.uploadUsers

Bulk-adds members to an existing org usergroup from a CSV file.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.uploadUsers
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.uploadUsers` |
| JavaScript (Bolt) | `app.client.admin.usergroups.uploadUsers` |
| Python (Bolt) | `app.client.admin_usergroups_uploadUsers` |
| Java (Bolt) | `app.client().adminUsergroupsUploadUsers` |

Example success response:

```json
{
  "ok": true,
  "successful_user_count": 2,
  "invalid_users": [
    {
      "user_id": "U0G9QF9C6",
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
| `id` | string | yes | — | Usergroup receiving the uploaded users. Example: `S0604QSJC`. |
| `file` | — | no | — | CSV file of users with columns in the order `member id, email`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_role_admin` | The user lacks permission to change the roles admin role. |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `invalid_auth` | The given workspace does not belong to this organization. |
| `invalid_usergroup` | No usergroup has the given ID. |
| `member_count_would_exceed_visible_limit` | The usergroup is visible and this would push its member count over the limit. |
| `no_valid_users` | The CSV contained no valid users. |
| `not_an_admin` | Restricted to admins and owners of an Enterprise+ workspace. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The caller cannot modify the usergroup, its membership is IdP-managed (change it via SCIM only), or it is @admins or @owners, whose members follow workspace roles. |
| `subteam_limit_exceeded` | A CSV upload is capped at 15k users. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |
| `unable_to_parse_csv` | The uploaded CSV could not be parsed. |

## Notes

- Limited to Enterprise Grid organizations and Enterprise+ workspaces that have Admin API access.
- `successful_user_count` gives the number added; failures are listed in `invalid_users`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
