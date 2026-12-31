---
source: https://docs.slack.dev/reference/methods/usergroups.users.list
---

# usergroups.users.list

Lists the members of a User Group.

## Signature / Usage

```http
GET https://slack.com/api/usergroups.users.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api usergroups.users.list` |
| JavaScript (Bolt) | `app.client.usergroups.users.list` |
| Python (Bolt) | `app.client.usergroups_users_list` |
| Java (Bolt) | `app.client().usergroupsUsersList` |

Example success response:

```json
{
  "ok": true,
  "users": [
    "U060R4BJ4",
    "W123A4BC5"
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
| `usergroup` | string | yes | — | Encoded ID of the group. Example: `S0604QSJC`. |
| `include_disabled` | boolean | no | — | Whether to return disabled groups too. Example: `true`. |
| `team_id` | string | no | — | Encoded team ID of the user group; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `no_such_subteam` | The usergroup ID matches nothing. |
| `plan_upgrade_required` | This workspace cannot use User Groups, which need the Standard plan or higher. |

## Notes

- `team_id` applies to org-level tokens only; with a workspace-level token it is ignored.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
