---
source: https://docs.slack.dev/reference/methods/apps.manifest.validate
---

# apps.manifest.validate

Validates an app manifest.

## Signature / Usage

```http
POST https://slack.com/api/apps.manifest.validate
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.manifest.validate` |
| JavaScript (Bolt) | `app.client.apps.manifest.validate` |
| Python (Bolt) | `app.client.apps_manifest_validate` |
| Java (Bolt) | `app.client().appsManifestValidate` |

Example success response:

```json
{
  "ok": true,
  "errors": []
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | App configuration access token. With a manager app token and `app_id`, validation works only for apps that the manager app manages. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `manifest` | string | yes | — | Manifest to check against the app manifest schema. |
| `app_id` | — | no | — | ID of the app whose configuration is being validated. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_edit_disabled` | Editing this app is not possible. |
| `app_not_eligible` | This API doesn't accept the specified app. |
| `app_not_owned_by_manager_app` | Validation is limited to apps the calling manager app manages (created via `apps.manifest.create` or adopted via `apps.connectManager`). |
| `failed_adding_collaborator` | Writing the new app's collaborator record failed. |
| `failed_creating_app` | The app model could not be created. |
| `invalid_app` | The manifest would not produce a valid app. |
| `invalid_app_id` | The app ID sent is invalid. |
| `invalid_manifest` | The manifest fails schema validation. |
| `no_permission` | The token's user lacks permission for this action. |
| `unknown_method` | The method is unknown. |

## Notes

- An `invalid_manifest` response means a schema mismatch; its `errors` array gives a `message` and a `pointer` to each problem location.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
