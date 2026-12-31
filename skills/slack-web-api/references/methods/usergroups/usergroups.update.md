---
source: https://docs.slack.dev/reference/methods/usergroups.update
---

# usergroups.update

Updates the properties of a User Group.

## Signature / Usage

```http
POST https://slack.com/api/usergroups.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api usergroups.update` |
| JavaScript (Bolt) | `app.client.usergroups.update` |
| Python (Bolt) | `app.client.usergroups_update` |
| Java (Bolt) | `app.client().usergroupsUpdate` |

Example success response:

```json
{
  "ok": true,
  "usergroup": {
    "id": "S0616NG6M",
    "team_id": "T060R4BHN",
    "is_usergroup": true,
    "name": "Marketing Team",
    "description": "Marketing gurus, PR experts and product advocates.",
    "handle": "marketing-team",
    "is_external": false,
    "date_create": 1447096577,
    "date_update": 1447102109,
    "date_delete": 0,
    "auto_type": null,
    "created_by": "U060R4BJ4",
    "updated_by": "U060R4BJ4",
    "deleted_by": null,
    "prefs": {
      "channels": [],
      "groups": []
    },
    "users": [
      "U060R4BJ4",
      "U060RNRCZ"
    ],
    "user_count": 1
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `usergroups:write` |
| User token scopes | `usergroups:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `usergroup` | — | yes | — | Encoded ID of the group to update. Example: `S0604QSJC`. |
| `channels` | array | no | — | Comma-separated encoded channel IDs that serve as the group's default channels. |
| `additional_channels` | array | no | — | Comma-separated encoded IDs of additional channels to which usergroup members can be custom added. |
| `description` | string | no | — | Brief description of the group. |
| `handle` | string | no | — | Mention handle, unique across channels, users and User Groups. |
| `include_count` | boolean | no | — | Whether to include the group's user count. Example: `true`. |
| `name` | string | no | — | Name of the User Group; must be unique among groups. Example: `My Test Team`. |
| `team_id` | — | no | — | Encoded ID of the group's team; required with an org token. |
| `enable_section` | boolean | no | — | Shows the group as a sidebar section for its members. Only meaningful when the group has at least one default channel. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_argument` | A required argument was omitted. |
| `paid_teams_only` | User Groups require the Standard plan or higher, which this workspace lacks. |
| `permission_denied` | The user may not update the User Group. |
| `too_many_linked_channels` | Too many channels for linking to a single usergroup. |
| `user_channel_limit_exceeded` | Adding these channels would push at least one member over their channel limit. |

## Notes

- Workspace settings must allow you to manage user groups, otherwise `permission_denied` is returned.
- To change that: click the workspace/organization name in the desktop sidebar, open Tools & settings > Workspace/Organization settings > Roles & permissions > Account types, then use the three-dot menu by each user group permission to set which roles have access.
- `team_id` applies to org-level tokens only; with a workspace-level token it is ignored.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
