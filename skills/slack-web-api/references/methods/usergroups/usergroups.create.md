---
source: https://docs.slack.dev/reference/methods/usergroups.create
---

# usergroups.create

Creates a User Group.

## Signature / Usage

```http
POST https://slack.com/api/usergroups.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api usergroups.create` |
| JavaScript (Bolt) | `app.client.usergroups.create` |
| Python (Bolt) | `app.client.usergroups_create` |
| Java (Bolt) | `app.client().usergroupsCreate` |

Example success response:

```json
    {
        "ok": true,
        "usergroup": {
            "id": "S0615G0KT",
            "team_id": "T060RNRCH",
            "is_usergroup": true,
            "name": "Marketing Team",
            "description": "Marketing gurus, PR experts and product advocates.",
            "handle": "marketing-team",
            "is_external": false,
            "date_create": 1446746793,
            "date_update": 1446746793,
            "date_delete": 0,
            "auto_type": null,
            "created_by": "U060RNRCZ",
            "updated_by": "U060RNRCZ",
            "deleted_by": null,
            "prefs": {
                "channels": [

                ],
                "groups": [

                ]
            },
            "user_count": "0"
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
| `name` | string | yes | — | Name of the User Group; must be unique among groups. Example: `My Test Team`. |
| `channels` | array | no | — | Comma-separated encoded channel IDs that serve as the group's default channels. |
| `additional_channels` | array | no | — | Comma-separated encoded IDs of additional channels to which usergroup members can be custom added. |
| `description` | string | no | — | Brief description of the group. |
| `handle` | string | no | — | Mention handle, unique across channels, users and User Groups. |
| `include_count` | boolean | no | — | Whether to include each group's user count. Example: `true`. |
| `team_id` | string | no | — | Encoded ID of the team to create the group in; required with an org token. |
| `enable_section` | boolean | no | — | Shows the group as a sidebar section for its members. Only meaningful when the group has at least one default channel. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_handle` | The handle is invalid. |
| `description_too_long` | The usergroup description is too long. |
| `forbidden_handle` | The handle is invalid. |
| `handle_already_exists` | This workspace already uses the handle. |
| `invalid_channel_provided` | The channel ID supplied is invalid. |
| `invalid_group_provided` | A group ID that is not valid was given. |
| `missing_argument` | A required argument was omitted. |
| `missing_subteam_name` | A subteam name must be given. |
| `name_already_exists` | The workspace already uses that name. |
| `name_too_long` | The name is too long. |
| `paid_teams_only` | Usergroups are limited to paid Slack teams. |
| `permission_denied` | The user may not create User Groups. |
| `plan_upgrade_required` | This workspace cannot use User Groups, which need the Standard plan or higher. |
| `target_team_must_be_specified_in_org_context` | The context team is an org, so a target team must be given. |
| `target_team_not_on_org` | The target team does not belong to the org in context. |
| `too_many_linked_channels` | The number of channels linked to one User Group would exceed the supported limit. |

## Notes

- Workspace settings must allow you to manage user groups, otherwise `permission_denied` is returned.
- The setting is under Tools & settings > Workspace settings > Permissions > User Groups, where you choose who may create, disable or modify groups.
- `team_id` matters only with org-level tokens and is ignored for workspace-level tokens.
- On success the usergroup object is returned, including its preferences.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
