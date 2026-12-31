---
source: https://docs.slack.dev/reference/methods/admin.usergroups.update
---

# admin.usergroups.update

Changes one or more properties of an existing org usergroup.

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.update` |
| JavaScript (Bolt) | `app.client.admin.usergroups.update` |
| Python (Bolt) | `app.client.admin_usergroups_update` |
| Java (Bolt) | `app.client().adminUsergroupsUpdate` |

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
    "description": "Marketing gurus, PR experts and product advocates.",
    "handle": "marketing-team",
    "is_external": false,
    "date_create": 1446746793,
    "date_update": 1446748371,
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
    "teams": [
      "T060RNRCZ"
    ],
    "user_count": 2,
    "channel_count": 1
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
| `id` | string | yes | — | Usergroup to modify. Example: `S0604QSJC`. |
| `name` | string | no | — | Group name. |
| `handle` | string | no | — | Unique handle used to mention the group in channels. |
| `description` | string | no | — | Purpose or description of the usergroup. |
| `is_visible` | boolean | no | — | Whether the client shows the usergroup. Enterprise+ workspaces always show them, so `false` fails there with `restricted_action`. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_handle` | Invalid handle: it must begin with a letter, digit or hyphen and contain only lowercase letters, digits, `.`, `-` and `_` (no spaces, accents or other punctuation). |
| `cannot_modify_pref_after_creation` | This preference is fixed at group creation and can't be changed later. |
| `description_too_long` | The description exceeds 140 characters. |
| `empty_name` | Nothing remains of the name after invalid characters are stripped. |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `forbidden_handle` | The handle is not allowed, since reserved ones like `admins` or `owners` cannot be used. |
| `forbidden_name` | The name is not allowed, since reserved ones like `team admins` or `team owners` cannot be used. |
| `handle_already_exists` | Update failed because another usergroup or entity uses the handle. |
| `handle_too_long` | The handle exceeds 100 characters. |
| `invalid_auth` | The given workspace does not belong to this organization. |
| `invalid_usergroup` | No usergroup has the given ID. |
| `name_already_exists` | Update failed because another usergroup has the name. |
| `name_too_long` | The name exceeds 100 characters. |
| `not_an_admin` | Restricted to admins and owners of an Enterprise+ workspace. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The caller cannot modify the usergroup, its name is IdP-managed, the request renamed @admins or @owners, or it tried to hide a usergroup on Enterprise+. |
| `too_many_usergroup_members_to_make_visible` | The group has too many members to be made visible. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |
| `user_channel_limit_exceeded` | Adding these channels would push at least one member over their channel limit. |
| `visible_group_needs_handle` | A handle is required to make the group visible. |

## Notes

- Limited to Enterprise Grid organizations and Enterprise+ workspaces that have Admin API access.
- Send only the properties to change; the rest stay as they are. The updated usergroup is returned.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
