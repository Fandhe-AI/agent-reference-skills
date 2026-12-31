---
source: https://docs.slack.dev/reference/methods/admin.teams.list
---

# admin.teams.list

Lists all workspaces in an Enterprise organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.teams.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.list` |
| JavaScript (Bolt) | `app.client.admin.teams.list` |
| Python (Bolt) | `app.client.admin_teams_list` |
| Java (Bolt) | `app.client().adminTeamsList` |

Example success response:

```json
{
  "ok": true,
  "teams": [
    {
      "id": "T1234",
      "name": "My Team",
      "discoverability": "hidden",
      "primary_owner": {
        "user_id": "W1234",
        "email": "bront@slack.com"
      },
      "team_url": "https://subarachnoid.slack.com/"
    }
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
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `limit` | integer | no | `100` | Maximum items to return; a positive integer up to 1000. Example: `50`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `5c3e53d5`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_cursor` | The cursor is invalid. |
| `invalid_limit` | The supplied `limit` was rejected as not valid. |
| `not_an_admin` | You need to be an org owner or admin to call this. |

## Notes

- The app must be installed by an Enterprise admin or owner across the whole organization, not on one workspace.
- An installing Org Admin or Owner needs the Channel Management role with access to public and private channels, or installation returns `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
