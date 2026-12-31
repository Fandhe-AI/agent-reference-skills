---
source: https://docs.slack.dev/reference/methods/admin.users.session.setSettings
---

# admin.users.session.setSettings

Sets user-level session settings (session duration and client-close behavior) for one or more users.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.session.setSettings
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.session.setSettings` |
| JavaScript (Bolt) | `app.client.admin.users.session.setSettings` |
| Python (Bolt) | `app.client.admin_users_session_setSettings` |
| Java (Bolt) | `app.client().adminUsersSessionSetSettings` |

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
| User token scopes | `admin.users:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user_ids` | array | yes | — | User IDs that receive the settings; minimum `1`, maximum `1000`. Example: `['U12345','U67890']`. |
| `duration` | integer | no | — | Session length in seconds. The description gives a minimum of `28800` (8 hours), while the schema lists `180`; the maximum is `315569520` (10 years). Example: `86400`. |
| `desktop_app_browser_quit` | boolean | no | — | End the session when the desktop app or browser window is closed. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_unauthorized` | The supplied token lacks permission for session revocation. |
| `at_least_one_session_setting_required` | Provide at least one session setting. |
| `bots_not_allowed` | This method doesn't list bot sessions. |
| `feature_not_enabled` | Only Enterprise organizations can use this method. |
| `internal_error` | Processing the request failed internally; please retry. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `not_an_admin` | Only an Org Owner or Admin may use this method. |
| `ratelimited` | This endpoint's rate limit has been hit. |
| `unable_to_update_existing_sessions` | New session settings could not be applied to existing user sessions. |
| `unknown_method` | This method cannot currently be used. |
| `user_not_found` | One or more requested users do not exist. |

## Notes

- Up to 1,000 users per call. The configurable aspects are `duration` and `desktop_app_browser_quit`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
