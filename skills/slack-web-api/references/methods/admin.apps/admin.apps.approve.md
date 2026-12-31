---
source: https://docs.slack.dev/reference/methods/admin.apps.approve
---

# admin.apps.approve

Approves an app for installation on a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.apps.approve
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.apps.approve` |
| JavaScript (Bolt) | `app.client.admin.apps.approve` |
| Python (Bolt) | `app.client.admin_apps_approve` |
| Java (Bolt) | `app.client().adminAppsApprove` |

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
| `allow_child_auto_install` | boolean | no | `false` | Pre-approves later child app installs from this manager app by auto-creating an Admin-Approved App automation rule. Example: `true`. |
| `app_id` | string | no | — | ID of the app to approve. Example: `A12345`. |
| `request_id` | string | no | — | ID of the request to approve. Example: `Ar12345`. |
| `team_id` | — | no | — | ID of the workspace on which to approve the app. Example: `T12345`. |
| `enterprise_id` | — | no | — | ID of the enterprise on which to approve the app. Example: `E12345`. |
| `user_scopes` | string | no | — | User scopes to approve for the app. Example: `emoji:read,pins:read`. |
| `bot_scopes` | string | no | — | Bot scopes to approve for the app. Example: `emoji:read,pins:read`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_management_app_not_installed_on_org` | An org-level install of the app management app is required. |
| `app_restricted_org_wide` | An org-wide restriction is already in place for the app. |
| `custom_integration_not_allowed_at_enterprise` | Returned for install requests on a custom integration app. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_app_id` | The `app_id` value is invalid. |
| `invalid_approved_acl` | The app was not approved because `approved_acl` is invalid or cannot apply to this request. |
| `invalid_request_id` | The `request_id` is not valid. |
| `invalid_scopes` | Nonexistent scopes were included in the request. |
| `not_an_admin` | You need to be an org owner or admin to call this. |
| `org_resolution_required` | `app_id` is certified but `team_id` belongs to an Enterprise org. |
| `request_already_resolved` | The app request was resolved previously. |
| `request_id_or_app_id_is_required` | Either `request_id` or `app_id` must be included. |
| `request_id_required_for_custom_integrations` | For a custom integration, `request_id` must be supplied. |
| `seamless_app_scopes_not_approved` | Approval installs a Seamless Authentication app, but it does not cover all requested bot scopes (the app changed after filing, or `app_id` was passed without `bot_scopes` and no request is open); nothing was installed and requests stay open, so approve the newest request or retry with covering `bot_scopes` (if the app changed while saving, the approval may already be recorded and either step completes the install). |
| `team_not_found` | The team ID was not found. |
| `too_many_ids_provided` | Only one of `app_id` and `request_id` is accepted. |
| `too_many_teams_provided` | Only one of `team_id` and `enterprise_id` is accepted. |

### Warnings

| Code | Meaning |
| --- | --- |
| `auto_install_rule_not_created` | The app was approved, but no auto-install rule for child apps was created (actor can't manage automation rules or saving failed); create it from automated app approval rules. |

## Notes

- Approves an install request or an app for a workspace or whole Enterprise organization; an org-approved app can still be restricted per workspace with `admin.apps.restrict`. An admin app using this org-wide disables the UI-based process and solely manages apps.
- Needs an `admin.*` scope (see `admin.apps:write`), requested by an Enterprise org admin or owner, with OAuth installation on the whole organization rather than a workspace.
- Give exactly one of `team_id` or `enterprise_id`, and `app_id` or `request_id` (from the `app_requested` event or `admin.apps.requests.list`).
- With `app_id`, the app's current manifest is approved even if changed since the request; with `request_id`, what the request asked for is granted.
- Pass `user_scopes` or `bot_scopes` to approve a subset (optional scopes); otherwise all requested scopes are granted.
- Org-level approval or resolution must be repeated at org level after any scope change. Adding new scopes requires reinstalling on the workspace, without workspace-level approval.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.apps methods](./README.md)
- [Scopes](../../scopes/README.md)
