---
source: https://docs.slack.dev/reference/methods/admin.usergroups.create
---

# admin.usergroups.create

Creates a new org-wide usergroup.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.create` |
| JavaScript (Bolt) | `app.client.admin.usergroups.create` |
| Python (Bolt) | `app.client.admin_usergroups_create` |
| Java (Bolt) | `app.client().adminUsergroupsCreate` |

Example success response:

```json
{
  "ok": true,
  "subteam": {
    "id": "S0604QSJC",
    "team_id": "E060RNRCZ",
    "enterprise_id": "E060RNRCZ",
    "is_subteam": true,
    "is_usergroup": true,
    "name": "Marketing Team",
    "description": "",
    "handle": "marketing-team",
    "is_external": false,
    "date_create": 1446746793,
    "date_update": 1446746793,
    "date_delete": 0,
    "auto_type": null,
    "auto_provision": false,
    "enterprise_subteam_id": "",
    "created_by": "U060R4BJ4",
    "updated_by": "U060R4BJ4",
    "deleted_by": null,
    "is_section": false,
    "is_editing_restricted": true,
    "is_membership_locked": true,
    "is_idp_group": false,
    "is_visible": true,
    "is_org_level": true,
    "user_count": 0,
    "channel_count": 0
  }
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
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `name` | string | yes | — | Usergroup name, which must be unique. |
| `handle` | string | no | — | Optional unique handle for mentioning the group in channels. |
| `purpose` | string | no | — | Optional text describing what the usergroup is for. |
| `is_visible` | boolean | no | — | Whether the client shows the usergroup. Enterprise+ workspaces always show them, so `false` fails there with `restricted_action`. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_handle` | Invalid handle: it must begin with a letter, digit or hyphen and contain only lowercase letters, digits, `.`, `-` and `_` (no spaces, accents or other punctuation). |
| `description_too_long` | The purpose exceeds 140 characters. |
| `empty_name` | Nothing remains of the name after invalid characters are stripped. |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `forbidden_handle` | The handle is not allowed, since reserved ones like `admins` or `owners` cannot be used. |
| `forbidden_name` | The name is not allowed, since reserved ones like `team admins` or `team owners` cannot be used. |
| `handle_already_exists` | Creation failed because another usergroup or entity uses the handle. |
| `handle_too_long` | The handle exceeds 100 characters. |
| `invalid_auth` | The given workspace does not belong to this organization. |
| `missing_subteam_name` | The given name is empty. |
| `name_already_exists` | Creation failed because another usergroup has the name. |
| `name_too_long` | The name exceeds 100 characters. |
| `not_an_admin` | Restricted to admins and owners of an Enterprise+ workspace. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The caller may not create usergroups, or tried to create a hidden one on Enterprise+. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- Limited to Enterprise Grid organizations and Enterprise+ workspaces that have Admin API access.
- Workspaces, channels and members can be associated with the new usergroup afterwards.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
