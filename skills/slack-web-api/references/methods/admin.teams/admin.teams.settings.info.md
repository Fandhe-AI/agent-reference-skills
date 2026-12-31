---
source: https://docs.slack.dev/reference/methods/admin.teams.settings.info
---

# admin.teams.settings.info

Fetches the settings information of a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.teams.settings.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.settings.info` |
| JavaScript (Bolt) | `app.client.admin.teams.settings.info` |
| Python (Bolt) | `app.client.admin_teams_settings_info` |
| Java (Bolt) | `app.client().adminTeamsSettingsInfo` |

Example success response:

```json
{
  "ok": true,
  "team": {
    "id": "string",
    "name": "string",
    "domain": "string",
    "email_domain": "string",
    "icon": "array",
    "enterprise_id": "string",
    "enterprise_name": "string",
    "default_channels": "array"
  }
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
| `team_id` | — | yes | — | The `team_id` value. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_to_fetch_info` | Fetching this workspace's information failed. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `team_not_found` | Lookup of `team_id` failed. |

## Notes

- Requires installation on the entire Enterprise organization by an org admin or owner; a single-workspace install is not enough.
- The installing Org Admin or Owner needs the Channel Management role with public and private channel access, else `not_allowed` at install.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
