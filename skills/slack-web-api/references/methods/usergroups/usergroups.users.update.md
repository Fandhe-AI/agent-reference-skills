---
source: https://docs.slack.dev/reference/methods/usergroups.users.update
---

# usergroups.users.update

Replaces the membership of a user group with the supplied user list.

## Signature / Usage

```http
POST https://slack.com/api/usergroups.users.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api usergroups.users.update` |
| JavaScript (Bolt) | `app.client.usergroups.users.update` |
| Python (Bolt) | `app.client.usergroups_users_update` |
| Java (Bolt) | `app.client().usergroupsUsersUpdate` |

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
| `usergroup` | string | yes | — | Encoded ID of the group to modify. Example: `S0604QSJC`. |
| `users` | array | yes | — | Comma-separated encoded user IDs forming the group's complete member list. Example: `U060R4BJ4,U060RNRCZ`. |
| `include_count` | boolean | no | — | Whether to include the group's user count. Example: `true`. |
| `team_id` | string | no | — | Encoded ID of the group's team; required with an org token. |
| `additional_channels` | array | no | — | Comma-separated encoded IDs of additional channels to which usergroup members can be custom added. |
| `is_shared` | boolean | no | — | Boolean flagging that the call is made while a shared section is being shared. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_modify_role_admin` | The user lacks permission to change the roles admin role. |
| `failed_for_some_users` | Some users do not belong to the workspace that holds this usergroup. |
| `invalid_users` | `users` was empty or not valid. |
| `missing_argument` | A required argument was omitted. |
| `no_users_provided` | `users` was omitted or empty. |
| `permission_denied` | The user may not change the user group's member list; check the workspace settings for who is allowed. |
| `plan_upgrade_required` | User groups require Standard or a higher plan, so this workspace has no access. |
| `subteam_max_users_exceeded` | The per-subteam user maximum is exceeded. |

## Notes

- The `users` list overwrites all current members; it cannot be used to empty a group. Use `usergroups.disable` instead, and `usergroups.enable` to restore it later.
- Guests and bot users cannot be added. The usage text names the errors `invalid_user`, or `single_channel_guests_cannot_be_added` for single-channel guests, while the error table lists `invalid_users`.
- Needs workspace settings that let you manage user groups, else `permission_denied` (see Tools & settings > Workspace settings > Permissions > User Groups).
- If group management is locked to admins, use a user token from someone with that permission. Bot tokens work only when the permission is set to `everyone`.
- Arguments can be sent form-encoded or as a JSON body, with the `users` array formatted accordingly; both behave the same.
- `team_id` applies to org-level tokens only; with a workspace-level token it is ignored.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
