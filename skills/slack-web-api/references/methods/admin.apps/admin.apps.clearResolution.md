---
source: https://docs.slack.dev/reference/methods/admin.apps.clearResolution
---

# admin.apps.clearResolution

Clears the resolution set on an app.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.clearResolution
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.clearResolution` |
| JavaScript (Bolt) | `app.client.admin.apps.clearResolution` |
| Python (Bolt) | `app.client.admin_apps_clearResolution` |
| Java (Bolt) | `app.client().adminAppsClearResolution` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.apps:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | ID of the app whose resolution to undo. Example: `A12345`. |
| `team_id` | — | no | — | Workspace from which to clear the resolution. Example: `T12345`. |
| `enterprise_id` | — | no | — | Enterprise from which to clear the resolution. Example: `E12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `app_management_app_not_installed_on_org` | An org-level install of the app management app is required. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_app_id` | The `app_id` value is invalid. |
| `no_resolution_found` | No existing resolution matches the supplied `team` and `app_id`. |
| `not_an_admin` | The method is reserved for org owners and admins. |
| `restricted_action` | The actor cannot access this resource's permissions. |
| `team_not_found` | The team ID was not found. |
| `too_many_teams_provided` | Send either `team_id` or `enterprise_id`, not both. |

## Notes

- Undoes `admin.apps.approve` or `admin.apps.restrict` for a workspace or enterprise.
- Provide exactly one of `team_id` or `enterprise_id`. `enterprise_id` clears the enterprise-level resolution only, not each workspace's; `team_id` clears one workspace.
- Needs an `admin.*` scope (see `admin.apps:write`), requested by an Enterprise org admin or owner and installed on the entire org, not a workspace.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
