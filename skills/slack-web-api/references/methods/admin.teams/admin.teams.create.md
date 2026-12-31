---
source: https://docs.slack.dev/reference/methods/admin.teams.create
---

# admin.teams.create

Creates a new workspace in an Enterprise organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.teams.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.teams.create` |
| JavaScript (Bolt) | `app.client.admin.teams.create` |
| Python (Bolt) | `app.client.admin_teams_create` |
| Java (Bolt) | `app.client().adminTeamsCreate` |

Example success response:

```json
{
  "ok": true,
  "team": "T12345"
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
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_domain` | string | yes | — | Domain for the team, e.g. `slacksoftballteam`; no longer than 21 characters. |
| `team_name` | string | yes | — | Display name of the team, e.g. Slack Softball Team. |
| `team_description` | string | no | — | Description of the team. |
| `team_discoverability` | string | no | — | Controls who may join: `open`, `closed`, `invite_only` or `unlisted`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_url` | The URL is invalid; a domain may be no longer than 21 characters. |
| `could_not_create_workspace` | Workspace creation failed. |
| `discoverability_setting_invalid` | The supplied discoverability setting isn't valid. |
| `domain_taken` | Someone already has the requested domain. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `must_provide_team_domain` | A team domain is required. |
| `must_provide_team_name` | A team name is required. |
| `name_taken_in_org` | The org already has a team with this name. |
| `not_an_admin` | You need to be an org owner or admin to call this. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.teams methods](./README.md)
- [Scopes](../../scopes/README.md)
