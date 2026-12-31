---
source: https://docs.slack.dev/reference/methods/apps.manifest.create
---

# apps.manifest.create

Creates an app from an app manifest.

## Signature / Usage

```http
POST https://slack.com/api/apps.manifest.create
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.manifest.create` |
| JavaScript (Bolt) | `app.client.apps.manifest.create` |
| Python (Bolt) | `app.client.apps_manifest_create` |
| Java (Bolt) | `app.client().appsManifestCreate` |

Example success response:

```json
{
  "ok": true,
  "app_id": "A012ABCD0A0",
  "credentials": {
    "client_id": "...",
    "client_secret": "...",
    "verification_token": "...",
    "signing_secret": "..."
  },
  "oauth_authorize_url": "https://slack.com/oauth/v2/authorize?client_id=...&scope=commands,workflow.steps:execute"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `app_configurations:write` |
| Configuration token scopes | `app_configurations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | App configuration access token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `manifest` | string | yes | — | JSON app manifest encoded as a string; must conform to the app manifest schema. |
| `team_id` | string | no | — | For org tokens, the team in which to create the app. |
| `generate_app_token` | boolean | no | — | `true` also returns an app-level token in `app_token` for Socket Mode. Requires `settings.socket_mode_enabled` to be `true` in the manifest, else `socket_mode_not_enabled`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `dynamic_client_registration_failed` | Dynamic Client Registration failed for an OAuth-protected MCP server or A2A agent. |
| `dynamic_client_registration_invalid_redirect_uri` | The remote server refused Slack's redirect URI during Dynamic Client Registration; it must allowlist `https://oauth2.slack.com/external/auth/callback`. |
| `dynamic_client_registration_invalid_response` | Dynamic Client Registration got an invalid response from the MCP server or A2A agent. |
| `dynamic_client_registration_missing_oauth_endpoints` | The MCP server or A2A agent OAuth metadata lacks a required authorization or token endpoint. |
| `dynamic_client_registration_not_supported` | The MCP server or A2A agent publishes no registration endpoint in its OAuth metadata, so it may lack Dynamic Client Registration; for A2A, use `manual_auth` in `a2a.auth_type` and name the sign-in provider in `a2a.auth_provider_key`. |
| `dynamic_client_registration_rejected` | The Dynamic Client Registration request was refused by the MCP server or A2A agent. |
| `enterprise_is_restricted` | Tokens at the org level are rejected. |
| `failed_adding_collaborator` | Writing the new app's collaborator record failed. |
| `failed_creating_app` | The app model could not be created. |
| `failed_datastore_operation` | Managing the datastore infrastructure failed. |
| `failed_generating_app_token` | Generating the app-level token failed. |
| `feature_not_enabled` | A required feature is off for this workspace. |
| `invalid_app` | The manifest would not produce a valid app. |
| `invalid_arguments` | The API arguments given are invalid. |
| `invalid_manager_app` | The caller is not enrolled as a manager app; it needs `app_configurations:write` in its configured scopes and manager app support enabled on its home team. |
| `invalid_manifest` | The manifest fails schema validation (see the additional errors field), or, for apps with an `a2a` section, the referenced agent card can't be read or used (the reason is in the `errors` entry's `message`). |
| `invalid_team_id` | The supplied team ID is invalid. |
| `managed_app_limit_reached` | The manager app cannot create more managed apps; its maximum is reached. |
| `not_in_team` | You cannot create an app in a team the user does not belong to. |
| `oauth_metadata_not_found` | OAuth metadata discovery failed for the MCP server or A2A agent; expose `.well-known/oauth-authorization-server` or `.well-known/openid-configuration`. |
| `ratelimited` | The create endpoint was called too many times in quick succession. |
| `restricted_action` | Guests cannot use a manager app's user token here; use the guest's own session token or the Slack CLI. |
| `socket_mode_not_enabled` | `generate_app_token` is `true` but the manifest does not set `settings.socket_mode_enabled` to `true`. |
| `unknown_method` | The method is unknown. |

## Notes

- An `invalid_manifest` response means the manifest does not match the schema; its `errors` array gives a `message` and a `pointer` to each problem location.
- Rate limit: Tier 1 (about 1 request per minute) with a configuration token or from the Slack CLI; Tier 2 for other callers such as manager app tokens.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
