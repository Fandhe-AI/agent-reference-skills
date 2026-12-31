---
source: https://docs.slack.dev/reference/methods/admin.users.getExpiration
---

# admin.users.getExpiration

Returns when a guest account expires.

## Signature / Usage

```http
GET https://slack.com/api/admin.users.getExpiration
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.getExpiration` |
| JavaScript (Bolt) | `app.client.admin.users.getExpiration` |
| Python (Bolt) | `app.client.admin_users_getExpiration` |
| Java (Bolt) | `app.client().adminUsersGetExpiration` |

Example success response:

```json
{
  "ok": true,
  "user": {
    "id": "U123ABC456",
    "email": "deactivate_user2@email.com",
    "is_restricted": false,
    "is_ultra_restricted": true,
    "expiration_ts": 0
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.users:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user_id` | — | yes | — | Guest user whose expiration is wanted. Example: `U123ABC456`. |
| `target_team` | — | no | — | With an org token and a team that belongs to the org, the call works at workspace level on that team; otherwise it applies to the org or team in context. Example: `T123ABC456`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `no_perms` | The user lacks the required permissions. |
| `not_permitted` | The action is not allowed. |
| `paid_teams_only` | Only paid teams can access this feature. |
| `target_team_not_on_org` | The target team does not belong to the org in context. |
| `team_not_found` | No such team. |
| `user_is_not_guest` | The target user is not a guest account. |
| `user_not_found` | No matching user. |

## Notes

- Without `target_team`, the expiration is that of the current team or org.
- With `target_team`, an org token is required and the expiration on that team is returned.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
