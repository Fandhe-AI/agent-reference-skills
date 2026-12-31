---
source: https://docs.slack.dev/reference/methods/admin.apps.requests.cancel
---

# admin.apps.requests.cancel

Cancels a team's app install request.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.requests.cancel
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.requests.cancel` |
| JavaScript (Bolt) | `app.client.admin.apps.requests.cancel` |
| Python (Bolt) | `app.client.admin_apps_requests_cancel` |
| Java (Bolt) | `app.client().adminAppsRequestsCancel` |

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
| User token scopes | `admin.apps:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `request_id` | string | yes | — | ID of the request to cancel. Example: `Ar12345`. |
| `team_id` | — | no | — | ID of the workspace the request belongs to. Example: `T12345`. |
| `enterprise_id` | — | no | — | ID of the enterprise the request belongs to. Example: `E12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_management_app_not_installed_on_org` | An org-level install of the app management app is required. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_auth` | The token is invalid or the actor lacks access. |
| `invalid_request_id` | The `request_id` is not valid. |
| `not_an_admin` | The method is reserved for org owners and admins. |
| `request_already_resolved` | This app request is already resolved. |
| `restricted_action` | The user is not authorized for this action. |
| `team_not_found` | The team ID was not found. |
| `too_many_teams_provided` | Send either `team_id` or `enterprise_id`, not both. |

## Notes

- Cancels requests created in a workspace or Enterprise organization.
- Needs `admin.apps:write`, requested by an Enterprise org admin or owner, with OAuth installation on the entire org rather than a workspace.
- `request_id` is required; obtain it from the `app_requested` event or `admin.apps.requests.list`.
- `enterprise_id` is required for requests created in an Enterprise organization, and `team_id` for requests of other teams in it.
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
