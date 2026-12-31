---
source: https://docs.slack.dev/reference/methods/apps.icon.set
---

# apps.icon.set

Sets an app's icon.

## Signature / Usage

```http
POST https://slack.com/api/apps.icon.set
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.icon.set` |
| JavaScript (Bolt) | `app.client.apps.icon.set` |
| Python (Bolt) | `app.client.apps_icon_set` |
| Java (Bolt) | `app.client().appsIconSet` |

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
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token with the required scopes, preferably in the `Authorization` header, else a POST parameter. A manager app bot token covers only apps it manages; its user token covers any app the user owns. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `app_id` | — | yes | — | App whose icon is being set. |
| `file` | — | no | — | Image file contents sent as `multipart/form-data`. |
| `url` | string | no | — | URL of a publicly hosted image, max 3000 characters. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_edit_disabled` | Editing this app is not possible. |
| `app_not_owned_by_manager_app` | A manager bot token was used for an app it doesn't manage; bot tokens may set icons only for managed apps (created via `apps.manifest.create` or adopted via `apps.connectManager`). |
| `error_bad_format` | The icon must be a valid image file. |
| `icon_not_accessible` | The icon URL is unreachable or returns an error such as 404; check that it is public and serves a valid image. |
| `internal_error` | An internal error occurred. |
| `invalid_app` | The app does not exist. |
| `invalid_app_id` | The app ID is invalid. |
| `invalid_icon_size` | Icons must measure from 512x512px up to 2000x2000px. |
| `invalid_parameters` | `URL` and `file` cannot both be set. |
| `missing_arguments` | Supply either `URL` or `file`. |
| `no_permission` | The user does not have the permissions the app requires. |
| `restricted_action` | Guests cannot use a manager app's user token here; use the guest's own session token or the Slack CLI. |
| `unable_to_open_file` | The file upload hit an error. |

## Notes

- Rate limit: Tier 1 (about one request per minute) for configuration token or Slack CLI calls; Tier 2 for other callers such as manager app tokens.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
