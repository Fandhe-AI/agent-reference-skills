---
source: https://docs.slack.dev/reference/methods/admin.teams.settings.setDiscoverability
---

# admin.teams.settings.setDiscoverability

Lets admins change a workspace's discoverability.

## Signature / Usage

```http
POST https://slack.com/api/admin.teams.settings.setDiscoverability
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.settings.setDiscoverability` |
| JavaScript (Bolt) | `app.client.admin.teams.settings.setDiscoverability` |
| Python (Bolt) | `app.client.admin_teams_settings_setDiscoverability` |
| Java (Bolt) | `app.client().adminTeamsSettingsSetDiscoverability` |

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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | — | yes | — | ID of the target workspace. |
| `discoverability` | string | yes | — | Discovery setting for the workspace: `open`, `invite_only`, `closed` or `unlisted`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `discoverability_setting_invalid` | The discovery setting must be `open`, `invite_only`, `closed` or `unlisted`. |
| `failed_to_set_discoverability` | Setting the workspace's discoverability failed. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `team_not_found` | Lookup of `team_id` failed. |

## Notes

- Requires installation on the entire Enterprise organization by an org admin or owner, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with public and private channel access, else `not_allowed` at install.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
