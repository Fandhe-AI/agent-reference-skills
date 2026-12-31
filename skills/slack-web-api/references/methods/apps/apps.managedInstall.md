---
source: https://docs.slack.dev/reference/methods/apps.managedInstall
---

# apps.managedInstall

Installs a managed app for a manager app without the user going through OAuth; success returns the app's tokens.

## Signature / Usage

```http
POST https://slack.com/api/apps.managedInstall
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.managedInstall` |
| JavaScript (Bolt) | `app.client.apps.managedInstall` |
| Python (Bolt) | `app.client.apps_managedInstall` |
| Java (Bolt) | `app.client().appsManagedInstall` |

Example success response:

```json
{
  "ok": true,
  "app_id": "A12345678",
  "team_id": "T09QDJ16458",
  "api_access_tokens": {
    "bot_access_token": "xoxb-..."
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `managed_apps:install` |
| User token scopes | `managed_apps:install` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | User or bot token of the manager app. With a bot token you can only reinstall a managed app that is already installed. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | string | yes | — | App ID; no further description is given. |
| `team_id` | string | no | — | Org tokens only (ignored for workspace-level tokens): a workspace ID to grant one workspace, or the enterprise ID to grant all. Cannot be combined with `team_ids`. |
| `team_ids` | array | no | — | Org tokens only (ignored otherwise): 1 to 100 workspace IDs to grant. An enterprise ID is rejected, so it never installs org-wide or marks future workspaces. Cannot be combined with `team_id`. Example: `['T00000001', 'T00000002']`. |
| `exclude_future_workspaces` | boolean | no | — | Relevant only for all-workspace grants (org token with no `team_id` or the enterprise ID), which by default also cover later-created workspaces; `true` grants only existing ones. Ignored for a single `team_id` or for `team_ids`. |
| `bot_scopes` | array | no | — | Bot scopes to request (max 255 items, 50 characters each); must be a subset of the configured ones. Defaults to all of them. |
| `user_scopes` | array | no | — | User scopes for a token issued to the calling user; subset of configured ones, default all (max 255 items, 50 characters each). Needs a manager app enabled for user scopes and a user token; bot tokens get `user_scopes_not_allowed_for_bot_token`. |
| `request_approval` | boolean | no | — | `true` files an admin approval request for the user when the result would be `app_approval_request_eligible`, returning `app_approval_request_pending` and `request_id`. Scope and app errors are checked first. User tokens only. |
| `approval_request_reason` | string | no | — | Plain-text reason (max 1000 characters; `<` and `>` rejected) shown to admins for a `request_approval` request. The default names the manager app and user. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_approval_required` | Admin Approved Apps is on, auto-install isn't possible and there's no approval request to act on (e.g. app approved but no matching automation rule); includes `oauth_authorize_url`, a link scoped to the token's workspace for manual installation. |
| `app_approval_request_denied` | The actor's approval request was denied, the org denied the app, or the workspace disallows approval requests; unless the org denied the app, includes `oauth_authorize_url` pinned to the refusing team (token's own workspace/org if its check refuses, else the org for an all-workspace install, or the refusing named workspace). |
| `app_approval_request_eligible` | This actor may request an Admin approval to install. The same error applies on an org with Admin Approved Apps off if a non-admin install would reach all workspaces without approval or a matching rule. Includes `oauth_authorize_url`, an authorize link pinned to whichever team refused: the token's own workspace or org if its check refuses; failing that, the org (all-workspace install) or the refusing named workspace. |
| `app_approval_request_pending` | The actor's approval request is pending; `request_id` is included if this call filed it via `request_approval`, plus `oauth_authorize_url` pinned to the refusing team (token's own workspace/org if its check refuses, else the org for an all-workspace install, or the refusing named workspace). |
| `app_not_supported` | Managed install doesn't support hosted apps. |
| `bot_can_only_reinstall` | A bot token can only reinstall a managed app already on the team (first installs need a user token); includes `oauth_authorize_url`, scoped to the token's workspace. |
| `feature_not_available` | This team cannot use partner install. |
| `installation_denied` | The actor is not permitted to install this app. |
| `installation_failed` | Either installation failed or a requested workspace grant was refused after install; retrying is safe because installs are idempotent and grants are additive and deduplicated. |
| `invalid_app` | The app is not valid for the team. |
| `invalid_app_id` | The supplied app ID does not work for this team and user. |
| `invalid_approval_request_reason` | `approval_request_reason` contains `<` or `>`; send plain text, since these could put links or mentions into the message to the admin. |
| `invalid_arguments` | Schema validation failed, e.g. `team_ids` is empty, exceeds 100 entries or contains a non-workspace ID. |
| `manager_app_not_eligible` | This manager app does not qualify for auto-installing child apps. |
| `request_approval_not_allowed_for_bot_token` | Using `request_approval` requires a user token, not a bot token. |
| `restricted_action` | The actor is not in the `team_id` workspace, or is a guest who cannot install the app (guests may install only managed apps that an admin, directly or via automation rule, approved on every target workspace); for bot tokens, the manager app needs access to that workspace. |
| `restricted_scopes` | A requested scope is restricted and the caller cannot grant it, e.g. admin or audit user scopes, or a Slack Connect bot scope. |
| `scopes_exceed_app_config` | The requested scopes go beyond the app's configuration. |
| `scopes_not_allowed_on_managed_app` | A managed app cannot hold `app_configurations:read`, `app_configurations:write` or `managed_apps:install`, but this one has such a scope. |
| `service_limits_exceeded` | The team exceeded its limit of installable apps/integrations. |
| `specify_team_id_or_team_ids` | Pass no more than one of `team_id` and `team_ids`; both were given. |
| `team_access_not_granted` | Access to the requested team is unavailable. |
| `unknown_method` | The method is unknown or not enabled. |
| `user_cannot_manage_app` | The actor lacks permission to manage this app installation. |
| `user_email_unverified` | The actor must verify their email before installing an app that can invite people to Slack. |
| `user_scopes_not_allowed_for_bot_token` | `user_scopes` cannot be used with a bot token, which never creates or changes user tokens; use a user token to request user scopes. |
| `user_scopes_not_permitted` | The manager app cannot install managed apps with user token scopes; keep only bot scopes in the manifest or have the user install manually. Includes `oauth_authorize_url`, an OAuth link scoped to the token's workspace. |
| `workspace_denied_app` | The target workspace itself, or the org, denies the app, so it cannot be granted there. This is checked before installation, so normally nothing gets installed. |

## Notes

- Bot-scope-only apps qualify; user scopes need Slack to enable the manager app (`user_scopes_not_permitted`). Org token: a first install with no target, or `team_id` as the enterprise ID, covers all workspaces; a bare reinstall keeps grants. Grants only add; revoke via `apps.managed.teamAccess.revoke`.
- `team_ids`: acting user must belong to each (else `restricted_action`, nothing granted); passing `team_id` too gives `specify_team_id_or_team_ids`; setup for lists finishes in background. Workspace tokens ignore both targets but still validate them. One call counts once for rate limits.
- All-workspace grants need an org admin/owner, app approval (covering user scopes; bot scopes not compared) or an automation rule; named ones follow each workspace's settings. Org-denied apps fail with `app_approval_request_denied`. `conversations.connect:manage` needs admin/owner; `:write` needs invite rights.
- First installs need a user token. A bot token can reinstall (useful if the authorizer is deactivated; some manifest changes need it) but cannot add restricted scopes. After `apps.manifest.update` returns `permissions_updated: true`, reinstall; on failure send the user to `oauth_authorize_url`.
- With `request_approval`, call again later: Slack does not notify the manager app. Open requests are not duplicated, but parallel calls can file two. Nothing is filed if that team has app approval off. With `team_ids`, only the first refusing workspace gets a request.
- Response `team_id` is the token's team (read `team_ids`); `api_access_tokens` may be empty, `bot_access_token` may be `""`, `app_level_token` needs Socket Mode. Errors may add `request_id`, `errors`, `oauth_authorize_url` (check the key; if absent, build one from `client_id` and manifest scopes).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
