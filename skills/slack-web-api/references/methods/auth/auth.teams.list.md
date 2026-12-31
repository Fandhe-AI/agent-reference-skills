---
source: https://docs.slack.dev/reference/methods/auth.teams.list
---

# auth.teams.list

Lists the workspaces your org-wide app has been approved for.

## Signature / Usage

```http
POST https://slack.com/api/auth.teams.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api auth.teams.list` |
| JavaScript (Bolt) | `app.client.auth.teams.list` |
| Python (Bolt) | `app.client.auth_teams_list` |
| Java (Bolt) | `app.client().authTeamsList` |

Example success response:

```json
{
  "ok": true,
  "teams": [
    {
      "name": "Shinichi's workspace",
      "id": "T12345678"
    },
    {
      "name": "Migi's workspace",
      "id": "T12345679"
    }
  ],
  "response_metadata": {
    "next_cursor": "dXNlcl9pZDo5MTQyOTI5Mzkz"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `limit` | integer | no | `100` | Maximum workspaces to return; a positive integer up to 1000. Example: `50`. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `5c3e53d5`. |
| `include_icon` | boolean | no | `false` | Whether to return URIs of each workspace's icon images. Example: `false`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `internal_error` | An internal error happened. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `invalid_cursor` | The cursor is invalid. |
| `invalid_limit` | The `limit` value is not valid. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [auth methods](./README.md)
- [Scopes](../../scopes/README.md)
