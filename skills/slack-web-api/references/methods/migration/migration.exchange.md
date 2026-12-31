---
source: https://docs.slack.dev/reference/methods/migration.exchange
---

# migration.exchange

Maps local user IDs to global user IDs for workspaces in an Enterprise organization.

## Signature / Usage

```http
GET https://slack.com/api/migration.exchange
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api migration.exchange` |
| JavaScript (Bolt) | `app.client.migration.exchange` |
| Python (Bolt) | `app.client.migration_exchange` |
| Java (Bolt) | `app.client().migrationExchange` |

Example success response:

```json
{
  "ok": true,
  "team_id": "T1KR7PE1W",
  "enterprise_id": "E1KQTNXE1",
  "user_id_map": {
    "U06UBSUN5": "W06M56XJM",
    "U06UEB62U": "W06PTT6GH",
    "U06UBSVB3": "W06PUUDLY",
    "U06UBSVDX": "W06PUUDMW",
    "W06UAZ65Q": "W06UAZ65Q"
  },
  "invalid_user_ids": [
    "U21ABZZXX"
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `tokens.basic` |
| User token scopes | `tokens.basic` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `users` | array | yes | — | Comma-separated user IDs, at most `400` per request. |
| `team_id` | string | no | — | Team ID beginning with `T`, for use with an org token. |
| `to_old` | boolean | no | — | `true` converts global `W` user IDs into workspace-specific `U` IDs. Default `false`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `not_enterprise_team` | The token's workspace is not in an Enterprise organization, so user IDs are unchanged and there is nothing to map. |
| `too_many_users` | `users` accepts no more than 400 user IDs per request. |

## Notes

- Send local IDs from the token's workspace to get global IDs (starting with `W` or `U`) in `user_id_map`. `to_old=true` reverses the direction.
- Best paired with disabling your app's translation layer, as a bulk conversion right after a workspace migrates.
- Any existing token authorized for the team can request mappings.
- `team_id` applies only to org-level tokens and is ignored for workspace tokens.
- Only for workspaces migrated to an Enterprise organization; others get `not_enterprise_team`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [migration methods](./README.md)
- [Scopes](../../scopes/README.md)
