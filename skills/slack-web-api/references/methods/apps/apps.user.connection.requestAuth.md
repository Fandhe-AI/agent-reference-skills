---
source: https://docs.slack.dev/reference/methods/apps.user.connection.requestAuth
---

# apps.user.connection.requestAuth

Opens or updates the calling app's standardized authentication modal.

## Signature / Usage

```http
POST https://slack.com/api/apps.user.connection.requestAuth
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.user.connection.requestAuth` |
| JavaScript (Bolt) | `app.client.apps.user.connection.requestAuth` |
| Python (Bolt) | `app.client.apps_user_connection_requestAuth` |
| Java (Bolt) | `app.client().appsUserConnectionRequestAuth` |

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
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `primary_provider` | object | yes | — | Connection to render; `icon_url` defaults to the app's avatar. |
| `trigger_id` | string | no | — | `trigger_id` from the `user_connection` event; opens a new modal. If `primary_provider` has an `auth_url`, Slack may open that immediately instead. |
| `user_id` | string | no | — | User whose auth modal is updated. Required without `trigger_id`; ignored when it is given. Example: `U12345678`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | No such app was found. |
| `auth_url_host_not_registered` | The provider `auth_url` host isn't registered by the app; add it to `features.user_connections.auth_hosts` in the manifest (subdomains are covered). |
| `disconnect_url_host_not_registered` | The provider `disconnect_url` host isn't registered by the app; add it to `features.user_connections.auth_hosts` in the manifest (subdomains are covered). |
| `expired_trigger_id` | The `trigger_id` from the Connect click is too old (the user sees an app-didn't-respond message about 3 seconds after clicking), so answer the `user_connection` event within 3 seconds. |
| `feature_not_enabled` | The standardized authentication modal is unavailable to this team or to the user who would see it. |
| `invalid_accessory_url` | A URL in an accessory overflow option uses a disallowed scheme; use HTTP or HTTPS. |
| `invalid_arguments` | Validation failed; every provider must set `is_connected` explicitly, since Slack records it against the user and cannot default it. |
| `invalid_auth` | Either the token is invalid or the app could not be authenticated. |
| `invalid_auth_url` | `auth_url` must be a plain HTTPS URL on a valid domain, with no authority credentials (they disguise the real host), IP literals or control characters; `localhost` or `127.0.0.1` is allowed only for an app neither distributed nor in the Slack Marketplace, when shown to its collaborators. |
| `invalid_disconnect_url` | The provider's `disconnect_url` must be a plain HTTPS URL on a valid domain; like `auth_url`, it may not contain embedded credentials, IP literals, or control characters (the same localhost exception applies) because Disconnect is shown in Slack UI under the app's name. |
| `invalid_trigger` | The `trigger_id` is invalid or has expired. |
| `invalid_view` | The user's existing auth modal could not be updated; if no modal is open, the call returns ok with the `auth_modal_not_found` warning instead. |
| `missing_target` | Provide `trigger_id` or `user_id`; neither was sent. |
| `user_connections_not_enabled` | The manifest does not declare `features.user_connections`, so the app cannot show the standard connect modal. |
| `user_not_found` | `user_id` is invalid, or this token cannot reach the user. |
| `view_open_failed` | The `trigger_id` was valid, but creating the modal view failed. |

### Warnings

| Code | Meaning |
| --- | --- |
| `auth_modal_not_found` | No auth modal was open for the user (likely dismissed), so nothing was updated; the connection status was still recorded, see `connection_status_recorded` or `connection_status_unchanged`. |
| `connection_status_out_of_date` | The primary provider's reported `is_connected` conflicted with Slack's record, which Slack updated to match; call `apps.user.connection.update` on connection changes to stay in sync. |
| `connection_status_recorded` | No modal changed, but Slack's connection record for the user was updated to the reported `is_connected` value. |
| `connection_status_unchanged` | No modal changed and nothing was written because Slack's record already matched the reported `is_connected` value. |

## Notes

- `primary_provider` takes the auth provider block's fields minus `type`, `block_id` and `fallback`; `value`, `name` and `is_connected` are required. Pass `trigger_id` or `user_id`.
- `trigger_id` (from `user_connection`) is single-use and expires in 30 seconds, but call at once: the user sees an error if no modal opens within about 3 seconds.
- `user_id` updates an open modal (for example after sign-in). If the user closed it, the call still succeeds with an `auth_modal_not_found` warning.
- Slack stores the passed `is_connected` as the user's connection status, so no separate update is needed after sign-in or disconnect. Without a modal, use `apps.user.connection.update`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
