---
source: https://docs.slack.dev/reference/methods/apps.manifest.update
---

# apps.manifest.update

Updates an existing app from an app manifest.

## Signature / Usage

```http
POST https://slack.com/api/apps.manifest.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.manifest.update` |
| JavaScript (Bolt) | `app.client.apps.manifest.update` |
| Python (Bolt) | `app.client.apps_manifest_update` |
| Java (Bolt) | `app.client().appsManifestUpdate` |

Example success response:

```json
{
  "ok": true,
  "app_id": "A012ABCD0A0",
  "permissions_updated": false
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `app_configurations:write` |
| User token scopes | `app_configurations:write` |
| Configuration token scopes | `app_configurations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | App configuration access token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `manifest` | string | yes | — | Full JSON app manifest as a string, valid against the manifest schema. It replaces the previous configuration, so include both changed and unchanged fields. |
| `app_id` | — | yes | — | ID of the app to update. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_edit_disabled` | Editing this app is not possible. |
| `app_not_eligible` | This API doesn't accept the specified app. |
| `app_not_found` | The app is missing or has been deleted. |
| `app_not_owned_by_manager_app` | Updates are limited to apps this manager app manages (via `apps.manifest.create` or `apps.connectManager`); apps under other managers or unmanaged apps can't be modified, even with the same owner. |
| `dynamic_client_registration_failed` | Dynamic Client Registration failed for an OAuth-protected MCP server or A2A agent. |
| `dynamic_client_registration_invalid_redirect_uri` | The remote server refused Slack's redirect URI during Dynamic Client Registration; it must allowlist `https://oauth2.slack.com/external/auth/callback`. |
| `dynamic_client_registration_invalid_response` | Dynamic Client Registration got an invalid response from the MCP server or A2A agent. |
| `dynamic_client_registration_missing_oauth_endpoints` | The MCP server or A2A agent OAuth metadata lacks a required authorization or token endpoint. |
| `dynamic_client_registration_not_supported` | The MCP server or A2A agent publishes no registration endpoint in its OAuth metadata, so it may lack Dynamic Client Registration; for A2A, use `manual_auth` in `a2a.auth_type` and name the sign-in provider in `a2a.auth_provider_key`. |
| `dynamic_client_registration_rejected` | The Dynamic Client Registration request was refused by the MCP server or A2A agent. |
| `failed_adding_collaborator` | Writing the new app's collaborator record failed. |
| `failed_creating_app` | The app model could not be created. |
| `failed_datastore_operation` | Managing the datastore infrastructure failed. |
| `internal_error` | An internal error occurred. |
| `invalid_app` | The manifest would not produce a valid app. |
| `invalid_app_id` | The app ID sent is invalid. |
| `invalid_manifest` | Schema validation of the manifest failed; with an `a2a` section, also returned for an unreadable or unusable agent card, explained in the `errors` entry's `message`. |
| `no_permission` | The user is not permitted to update the app. |
| `oauth_metadata_not_found` | OAuth metadata discovery failed for the MCP server or A2A agent; expose `.well-known/oauth-authorization-server` or `.well-known/openid-configuration`. |
| `ratelimited` | The update endpoint was called too many times in quick succession. |
| `restricted_action` | Guests cannot use a manager app's user token here; use the guest's own session token or the Slack CLI. |
| `unknown_method` | The method is unknown. |

## Notes

- The submitted manifest replaces the whole configuration, so include unchanged fields too.
- A manager app token can update only apps that the manager app manages.
- An `invalid_manifest` response means a schema mismatch; its `errors` array gives a `message` and a `pointer` to each problem location.
- Rate limit: Tier 1 (about 1 request per minute) with a configuration token or from the Slack CLI; Tier 2 for other callers such as manager app tokens.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
