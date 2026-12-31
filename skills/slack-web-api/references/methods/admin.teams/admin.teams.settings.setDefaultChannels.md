---
source: https://docs.slack.dev/reference/methods/admin.teams.settings.setDefaultChannels
---

# admin.teams.settings.setDefaultChannels

Sets a workspace's default channels.

## Signature / Usage

```http
GET https://slack.com/api/admin.teams.settings.setDefaultChannels
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.settings.setDefaultChannels` |
| JavaScript (Bolt) | `app.client.admin.teams.settings.setDefaultChannels` |
| Python (Bolt) | `app.client.admin_teams_settings_setDefaultChannels` |
| Java (Bolt) | `app.client().adminTeamsSettingsSetDefaultChannels` |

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
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | — | yes | — | Workspace ID whose default channel is being set. |
| `channel_ids` | array | yes | — | Array of 1 to 100 channel IDs. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_to_set_default_channels` | Setting the default channel failed. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_auth` | The token is not authorized for the requested `team_id`. |
| `not_an_admin` | You need to be an org owner or admin to call this. |
| `one_or_more_invalid_channels` | At least one supplied channel ID is invalid. |
| `restricted_action` | The actor has no admin permissions on the team in context. |
| `team_not_found` | No team was found for `team_id`. |

## Notes

- New members of the workspace join default channels automatically.
- Requires installation on the entire Enterprise organization by an org admin or owner, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with public and private channel access, else `not_allowed` at install.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
