---
source: https://docs.slack.dev/reference/methods/dnd.teamInfo
---

# dnd.teamInfo

Returns current Do Not Disturb settings for up to 50 users on a team.

## Signature / Usage

```http
GET https://slack.com/api/dnd.teamInfo
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api dnd.teamInfo` |
| JavaScript (Bolt) | `app.client.dnd.teamInfo` |
| Python (Bolt) | `app.client.dnd_teamInfo` |
| Java (Bolt) | `app.client().dndTeamInfo` |

Example success response:

```json
{
  "ok": true,
  "users": {
    "U023BECGF": {
      "dnd_enabled": true,
      "next_dnd_start_ts": 1450387800,
      "next_dnd_end_ts": 1450423800
    },
    "W058CJVAA": {
      "dnd_enabled": false,
      "next_dnd_start_ts": 1,
      "next_dnd_end_ts": 1
    }
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `dnd:read` |
| User token scopes | `dnd:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `users` | string | yes | — | Comma-separated users whose Do Not Disturb status is fetched. Example: `U1234,W4567`. |
| `team_id` | string | no | — | Encoded ID of the team the listed users belong to; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `no_users_provided` | More than one user must be supplied. |
| `user_not_visible` | The user is not visible for this request. |

## Notes

- The `users` argument is now required.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [dnd methods](./README.md)
- [Scopes](../../scopes/README.md)
