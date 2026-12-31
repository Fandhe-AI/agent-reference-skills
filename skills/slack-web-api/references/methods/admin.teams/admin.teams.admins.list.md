---
source: https://docs.slack.dev/reference/methods/admin.teams.admins.list
---

# admin.teams.admins.list

Lists every admin of a given workspace.

## Signature / Usage

```http
GET https://slack.com/api/admin.teams.admins.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.admins.list` |
| JavaScript (Bolt) | `app.client.admin.teams.admins.list` |
| Python (Bolt) | `app.client.admin_teams_admins_list` |
| Java (Bolt) | `app.client().adminTeamsAdminsList` |

Example success response:

```json
{
  "ok": true,
  "admin_ids": [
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
| `limit` | integer | no | — | Maximum number of items to return. Example: `200`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `dXNlcjpVMEc5V0ZYTlo=`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_auth` | The token is not authorized for the requested `team_id`. |
| `invalid_cursor` | The cursor is invalid. |
| `invalid_limit` | `limit` must be in the range 1 to 1000, inclusive. |
| `not_an_admin` | You need to be an org owner or admin to call this. |
| `team_not_found` | No team was found for `team_id`. |

## Notes

- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
