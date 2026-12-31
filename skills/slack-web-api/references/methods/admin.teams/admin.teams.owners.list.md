---
source: https://docs.slack.dev/reference/methods/admin.teams.owners.list
---

# admin.teams.owners.list

Lists every owner of a given workspace.

## Signature / Usage

```http
GET https://slack.com/api/admin.teams.owners.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.owners.list` |
| JavaScript (Bolt) | `app.client.admin.teams.owners.list` |
| Python (Bolt) | `app.client.admin_teams_owners_list` |
| Java (Bolt) | `app.client().adminTeamsOwnersList` |

Example success response:

```json
{
  "ok": true,
  "owner_ids": [
    "U1234"
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.teams:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | — | yes | — | The `team_id` value. |
| `limit` | integer | no | `100` | Maximum items to return, from 1 to 1000 inclusive. Example: `100`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_auth` | The token is not authorized for the requested team. |
| `invalid_cursor` | The cursor is invalid. |
| `not_an_admin` | You need to be an org owner or admin to call this. |
| `team_not_found` | No team was found for `team_id`. |

## Notes

- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
