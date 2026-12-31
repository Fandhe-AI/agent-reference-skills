---
source: https://docs.slack.dev/reference/methods/admin.usergroups.listChannels
---

# admin.usergroups.listChannels

Lists the channels linked to an org-level IdP group (user group).

## Signature / Usage

```http
POST https://slack.com/api/admin.usergroups.listChannels
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.usergroups.listChannels` |
| JavaScript (Bolt) | `app.client.admin.usergroups.listChannels` |
| Python (Bolt) | `app.client.admin_usergroups_listChannels` |
| Java (Bolt) | `app.client().adminUsergroupsListChannels` |

Example success response:

```json
{
  "ok": true,
  "channels": [
    {
      "id": "C024BE91L",
      "name": "fun",
      "team_id": "T024BE911",
      "num_members": 34
    },
    {
      "id": "C024BE91K",
      "name": "more fun",
      "team_id": "T024BE912"
    },
    {
      "id": "C024BE91M",
      "name": "public-channel",
      "team_id": "T024BE911",
      "is_redacted": true,
      "num_members": 34
    },
    {
      "id": "C024BE91N",
      "name": "some more fun",
      "team_id": "T024BE921"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.usergroups:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `usergroup_id` | — | yes | — | IdP group whose default channels are listed. Example: `S00000000`. |
| `team_id` | string | no | — | Workspace ID. Example: `T00000000`. |
| `include_num_members` | boolean | no | — | Whether to include each channel's member count. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this workspace. |
| `invalid_auth` | The given workspace does not belong to this Enterprise organization. |
| `invalid_user` | The user making the call is not valid. |
| `not_allowed` | The caller is neither an admin nor holds the required role. |
| `not_an_admin` | The token is not tied to an Org Admin or Owner. |
| `not_an_enterprise` | The supplied token is outside any Enterprise organization. |
| `team_not_found` | The workspace was not found. |
| `usergroup_not_found` | The given IdP group does not exist or was not found. |
| `usergroup_not_linked_to_team` | The IdP group has no link to the specified workspace. |

## Notes

- Only channels visible to the token, and so to the installing Org Admin or Owner, are returned.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.usergroups methods](./README.md)
- [Scopes](../../scopes/README.md)
