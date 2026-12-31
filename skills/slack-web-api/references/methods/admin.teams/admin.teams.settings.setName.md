---
source: https://docs.slack.dev/reference/methods/admin.teams.settings.setName
---

# admin.teams.settings.setName

Renames a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.teams.settings.setName
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.settings.setName` |
| JavaScript (Bolt) | `app.client.admin.teams.settings.setName` |
| Python (Bolt) | `app.client.admin_teams_settings_setName` |
| Java (Bolt) | `app.client().adminTeamsSettingsSetName` |

Example success response:

```json
    {
        "ok": true
    }
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.teams:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | — | yes | — | Workspace ID whose name is being set. |
| `name` | string | yes | — | New workspace name. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_to_set_name` | Setting the name failed. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `team_not_found` | `team_id` could not be resolved. |

## Notes

- Requires installation on the entire Enterprise organization by an org admin or owner, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with public and private channel access, else `not_allowed` at install.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
