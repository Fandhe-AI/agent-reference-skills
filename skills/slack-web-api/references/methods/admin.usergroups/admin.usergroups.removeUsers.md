---
source: https://docs.slack.dev/reference/methods/admin.usergroups.removeUsers
---

# admin.usergroups.removeUsers

Removes members from an existing org usergroup.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.removeUsers
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.removeUsers` |
| JavaScript (Bolt) | `app.client.admin.usergroups.removeUsers` |
| Python (Bolt) | `app.client.admin_usergroups_removeUsers` |
| Java (Bolt) | `app.client().adminUsergroupsRemoveUsers` |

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
| User token scopes | `admin.usergroups:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `id` | string | yes | — | Usergroup losing the users. Example: `S0604QSJC`. |
| `users` | array | yes | — | Encoded user IDs to remove, as a JSON array or comma-separated string; at most `15000`. Example: `U060R4BJ4,U060RNRCZ`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `invalid_auth` | The given workspace does not belong to this organization. |
| `invalid_usergroup` | No usergroup has the given ID. |
| `invalid_users` | At least one user cannot be removed from the usergroup. |
| `not_an_admin` | Restricted to admins and owners of an Enterprise+ workspace. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The caller cannot modify the usergroup, its membership is IdP-managed (change it via SCIM only), or it is @admins or @owners, whose members follow workspace roles. |
| `two_factor_recovery_frozen` | You recently got your account back without 2FA, so removing usergroup members is blocked for now; this also appears when recovery status cannot be checked. Retry later. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |
| `user_not_found` | Some supplied users are invalid or not organization members. |

## Notes

- Limited to Enterprise Grid organizations and Enterprise+ workspaces that have Admin API access.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
