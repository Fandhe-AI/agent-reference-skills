---
source: https://docs.slack.dev/reference/methods/apps.manifest.delete
---

# apps.manifest.delete

Permanently deletes an app that was created through app manifests.

## Signature / Usage

```http
POST https://slack.com/api/apps.manifest.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.manifest.delete` |
| JavaScript (Bolt) | `app.client.apps.manifest.delete` |
| Python (Bolt) | `app.client.apps_manifest_delete` |
| Java (Bolt) | `app.client().appsManifestDelete` |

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
| `app_id` | — | yes | — | ID of the app to delete. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_eligible` | This API doesn't accept the specified app. |
| `app_not_found` | The requested app wasn't found. |
| `app_not_owned_by_manager_app` | Deletion is limited to apps the calling manager app manages (created via `apps.manifest.create` or adopted via `apps.connectManager`). |
| `internal_error` | An internal error occurred. |
| `invalid_app_id` | The app ID sent was invalid. |
| `no_permission` | The token's user lacks permission for this action. |
| `published_app_only` | Only published app IDs may perform this action. |
| `restricted_action` | Guests cannot use a manager app's user token here; use the guest's own session token or the Slack CLI. |

## Notes

- A manager app token can delete only apps that the manager app manages.
- Rate limit: Tier 1 (about 1 request per minute) with a configuration token or from the Slack CLI; Tier 2 for other callers such as manager app tokens.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
