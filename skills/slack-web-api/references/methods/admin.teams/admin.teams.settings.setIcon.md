---
source: https://docs.slack.dev/reference/methods/admin.teams.settings.setIcon
---

# admin.teams.settings.setIcon

Changes a workspace's icon.

## Signature / Usage

```http
GET https://slack.com/api/admin.teams.settings.setIcon
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.settings.setIcon` |
| JavaScript (Bolt) | `app.client.admin.teams.settings.setIcon` |
| Python (Bolt) | `app.client.admin_teams_settings_setIcon` |
| Java (Bolt) | `app.client().adminTeamsSettingsSetIcon` |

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
| `image_url` | string | yes | — | URL of the image to use as the icon. Example: `http://mysite.com/icon.jpeg`. |
| `team_id` | — | yes | — | Workspace ID whose icon is being set. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `failed_to_set_icon` | Saving the URL to the database failed; it may be transient, so retry shortly. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_auth` | The token is not authorized for the requested `team_id`. |
| `invalid_url` | The URL is not valid. |
| `not_an_admin` | You need to be an org owner or admin to call this. |
| `team_not_found` | No team was found for `team_id`. |

## Notes

- Requires installation on the entire Enterprise organization by an org admin or owner, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with public and private channel access, else `not_allowed` at install.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
