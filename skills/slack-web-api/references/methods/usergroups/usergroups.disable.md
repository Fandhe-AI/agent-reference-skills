---
source: https://docs.slack.dev/reference/methods/usergroups.disable
---

# usergroups.disable

Disables a User Group.

## Signature / Usage

```http
POST https://slack.com/api/usergroups.disable
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api usergroups.disable` |
| JavaScript (Bolt) | `app.client.usergroups.disable` |
| Python (Bolt) | `app.client.usergroups_disable` |
| Java (Bolt) | `app.client().usergroupsDisable` |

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
            "date_update": 1446747568,
            "date_delete": 1446747568,
            "auto_type": null,
            "created_by": "U060RNRCZ",
            "updated_by": "U060RNRCZ",
            "deleted_by": "U060RNRCZ",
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
| `usergroup` | — | yes | — | Encoded ID of the group to disable. Example: `S0604QSJC`. |
| `include_count` | boolean | no | — | Whether to include the group's user count. Example: `true`. |
| `team_id` | — | no | — | Encoded ID of the team that holds the group; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_argument` | A required argument was omitted. |
| `permission_denied` | The user may not disable the User Group. |
| `plan_upgrade_required` | This workspace cannot use User Groups, which need the Standard plan or higher. |
| `target_team_must_be_specified_in_org_context` | The context team is an org, so a target team must be given. |
| `target_team_not_on_org` | The target team does not belong to the org in context. |

## Notes

- A disabled group has a non-zero `date_delete`.
- `team_id` applies to org-level tokens only; with a workspace-level token it is ignored.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
