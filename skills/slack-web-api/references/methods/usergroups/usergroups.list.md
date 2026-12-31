---
source: https://docs.slack.dev/reference/methods/usergroups.list
---

# usergroups.list

Lists every User Group in a team, optionally including disabled ones.

## Signature / Usage

```http
GET https://slack.com/api/usergroups.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api usergroups.list` |
| JavaScript (Bolt) | `app.client.usergroups.list` |
| Python (Bolt) | `app.client.usergroups_list` |
| Java (Bolt) | `app.client().usergroupsList` |

Example success response:

```json
{
  "ok": true,
  "usergroups": [
    {
      "id": "S0614TZR7",
      "team_id": "T060RNRCH",
      "is_usergroup": true,
      "name": "Team Admins",
      "description": "A group of all Administrators on your team.",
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
      "user_count": "2"
    },
    {
      "id": "S06158AV7",
      "team_id": "T060RNRCH",
      "is_usergroup": true,
      "name": "Team Owners",
      "description": "A group of all Owners on your team.",
      "handle": "owners",
      "is_external": false,
      "date_create": 1446678371,
      "date_update": 1446678371,
      "date_delete": 0,
      "auto_type": "owner",
      "created_by": "USLACKBOT",
      "updated_by": "USLACKBOT",
      "deleted_by": null,
      "prefs": {
        "channels": [],
        "groups": []
      },
      "user_count": "1"
    },
    {
      "id": "S0615G0KT",
      "team_id": "T060RNRCH",
      "is_usergroup": true,
      "name": "Marketing Team",
      "description": "Marketing gurus, PR experts and product advocates.",
      "handle": "marketing-team",
      "is_external": false,
      "date_create": 1446746793,
      "date_update": 1446747767,
      "date_delete": 1446748865,
      "auto_type": null,
      "created_by": "U060RNRCZ",
      "updated_by": "U060RNRCZ",
      "deleted_by": null,
      "prefs": {
        "channels": [],
        "groups": []
      },
      "user_count": "0"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `usergroups:read` |
| User token scopes | `usergroups:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `include_count` | boolean | no | — | Whether to include each group's user count. Example: `true`. |
| `include_disabled` | boolean | no | — | Whether to return disabled groups too. Example: `true`. |
| `include_users` | boolean | no | — | Whether to include each group's user list. Example: `true`. |
| `team_id` | string | no | — | Encoded team ID of the user group; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `invalid_team` | The subteam's team could not be found. |
| `missing_argument` | A required argument was omitted. |
| `plan_upgrade_required` | This workspace cannot use User Groups, which need the Standard plan or higher. |
| `users_not_found` | Users could not be found on the subteam. |

## Notes

- The returned usergroup objects have no particular order.
- `team_id` applies to org-level tokens only; with a workspace-level token it is ignored.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
