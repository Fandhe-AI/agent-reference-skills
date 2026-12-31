---
source: https://docs.slack.dev/reference/methods/admin.apps.restrict
---

# admin.apps.restrict

Blocks an app from being installed on a workspace or across an Enterprise organization.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.restrict
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.restrict` |
| JavaScript (Bolt) | `app.client.admin.apps.restrict` |
| Python (Bolt) | `app.client.admin_apps_restrict` |
| Java (Bolt) | `app.client().adminAppsRestrict` |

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
| `app_id` | string | no | — | ID of the app to restrict. Example: `A12345`. |
| `request_id` | string | no | — | ID of the request to restrict. Example: `Ar12345`. |
| `team_id` | — | no | — | ID of the workspace on which to restrict the app. Example: `T12345`. |
| `enterprise_id` | — | no | — | ID of the enterprise on which to restrict the app. Example: `E12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_management_app_not_installed_on_org` | An org-level install of the app management app is required. |
| `custom_integration_not_allowed_at_enterprise` | Returned for install requests on a custom integration app. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_app_id` | The `app_id` value is invalid. |
| `invalid_request_id` | The `request_id` is not valid. |
| `invalid_scopes` | Some of the scopes given don't exist. |
| `not_an_admin` | The method is reserved for org owners and admins. |
| `request_already_resolved` | This app request is already resolved. |
| `request_id_or_app_id_is_required` | Provide a `request_id` or an `app_id`. |
| `request_id_required_for_custom_integrations` | Custom integrations require a `request_id`. |
| `team_not_found` | The team ID was not found. |
| `too_many_ids_provided` | Send either `app_id` or `request_id`, not both. |
| `too_many_teams_provided` | Send either `team_id` or `enterprise_id`, not both. |

## Notes

- Denies an install request or restricts an app, per workspace or enterprise-wide. An enterprise restriction voids existing workspace approvals and blocks separate workspace-level approval.
- Existing installations stay in place; only future installs are prevented.
- Needs an `admin.*` scope (see `admin.apps:write`), requested by an Enterprise org admin or owner, with OAuth installation on the whole org, not one workspace.
- Pass exactly one of `team_id` or `enterprise_id`, plus `app_id` or `request_id` (from the `app_requested` event or `admin.apps.requests.list`).
- An admin app that approves or restricts installs org-wide disables the UI-based process and solely manages apps.
- Corrected from the official docs: the description of `team_id`, `enterprise_id` says "approve", copied from the approving method.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
