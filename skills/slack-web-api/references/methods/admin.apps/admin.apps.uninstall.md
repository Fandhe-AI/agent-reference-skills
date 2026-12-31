---
source: https://docs.slack.dev/reference/methods/admin.apps.uninstall
---

# admin.apps.uninstall

Uninstalls an app from one or more workspaces or from a whole Enterprise organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.uninstall
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.uninstall` |
| JavaScript (Bolt) | `app.client.admin.apps.uninstall` |
| Python (Bolt) | `app.client.admin_apps_uninstall` |
| Java (Bolt) | `app.client().adminAppsUninstall` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 1: 1+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | ID of the app to be uninstalled. Example: `A12345`. |
| `team_ids` | string | no | — | Workspace IDs to uninstall from, at most 100. With an org-level token, either this or `enterprise_id` is required. |
| `enterprise_id` | string | no | — | Enterprise from which to remove the app entirely, across every workspace. With an org-level token, either this or `team_ids` is required. Example: `E12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | The supplied `app_id` matched no app. |
| `can_not_uninstall` | The API can't uninstall this application. |
| `enterprise_not_found` | The supplied `enterprise_id` could not be found. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `must_revoke_access` | This API cannot uninstall org-deployed apps from individual workspaces. |
| `permission_denied` | You may not uninstall apps from the requested org or workspaces. |
| `restricted_action` | The user lacks authorization for the action. |
| `specify_enterprise_or_teams` | Pass exactly one of `enterprise_id` and `team_ids`. |
| `teams_not_found` | Some of the supplied `team_ids` were not found. |
| `too_many_teams` | `team_ids` contains too many IDs. |

## Notes

- Irreversible: restoring the app requires users to reinstall it manually.
- Specify the target with exactly one of `enterprise_id` or `team_ids`.
- Admin apps tied to SCIM, app management and some other enterprise features are not removable this way; ask the Slack Help Center.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
