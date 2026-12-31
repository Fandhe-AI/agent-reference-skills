---
source: https://docs.slack.dev/reference/objects/usergroup-object
---

# Usergroup object

Describes a user group that can be mentioned by handle.

## Signature / Usage

```json
{
    "id": "S123ABC456",
    "team_id": "T060RNRCH",
    "is_usergroup": true,
    "name": "Workspace Admins",
    "description": "A group of all Administrators on your workspace.",
    "handle": "admins",
    "is_external": false,
    "date_create": 1446598059,
    "date_update": 1446670362,
    "date_delete": 0,
    "auto_type": "admin",
    "created_by": "USLACKBOT",
    "updated_by": "U060RNRCZ",
    "deleted_by": null,
    "prefs": {
        "channels": [],
        "groups": []
    },
    "users": [
        "U060RNRCZ",
        "U060ULRC0",
        "U06129G2V",
        "U061309JM"
    ],
    "user_count": "4"
}
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `id` | String | Usergroup ID |
| `team_id` | String | Team ID |
| `name` | String | Friendly name |
| `handle` | String | Mention name, without the `@` |
| `description` | String | Purpose (optional) |
| `auto_type` | String or null | `admins` (Workspace Admins), `owner` (Workspace Owners) or `null` (custom) |
| `auto_provision` | Boolean | Members auto-provisioned; required |
| `is_usergroup` | Boolean | Is a user group |
| `is_subteam` | Boolean | Is a subteam; required |
| `enterprise_subteam_id` | String | Enterprise subteam ID; required |
| `enterprise_id` | String (`enterprise_id`) | Owning org |
| `is_org_level` | Boolean | Enterprise-wide group |
| `teams` | Array of `workspace_id` | Workspaces of an org-level group |
| `is_external` | Boolean | External |
| `is_idp_group` | Boolean | Synced from an identity provider (SCIM/SSO) |
| `is_membership_locked` | Boolean | Membership changes locked |
| `is_editing_restricted` | Boolean | Editing restricted |
| `is_section` | Boolean | Represents a sidebar section |
| `is_visible` | Boolean | Visible to members |
| `date_create` | Unix timestamp | Created |
| `date_update` | Unix timestamp | Updated |
| `date_delete` | Unix timestamp | Non-zero when disabled |
| `created_by` | String or null | Creator |
| `updated_by` | String or null | Last updater |
| `deleted_by` | String or null | Deleter |
| `prefs` | Object | Default `channels` and `groups` joined by new members, plus `file_id` and `additional_channels` (array of `channel_id`) |
| `channels` | Array of `channel_id` | Associated channels |
| `channel_count` | Integer | Number of associated channels |
| `users` | Array | Member user IDs; included when `include_users` is enabled on some endpoints |
| `user_count` | Integer | Member total |

## Notes

- The source example differs from the field table: `auto_type` is `"admin"` (table: `admins`) and `user_count` is the string `"4"` (table: Integer).

## Related

- [User object](./user-object.md)
