---
source: https://docs.slack.dev/reference/methods/admin.users.session.getSettings
---

# admin.users.session.getSettings

Returns user-specific session settings for the given users: maximum session duration and whether closing the client ends the session.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.session.getSettings
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.session.getSettings` |
| JavaScript (Bolt) | `app.client.admin.users.session.getSettings` |
| Python (Bolt) | `app.client.admin_users_session_getSettings` |
| Java (Bolt) | `app.client().adminUsersSessionGetSettings` |

Example success response:

```json
{
  "ok": true,
  "session_settings": [
    {
      "user_id": "U1234",
      "desktop_app_browser_quit": true,
      "duration": 315569520
    }
  ],
  "no_settings_applied": []
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.users:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `user_ids` | array | yes | — | IDs of the users to look up. A user without any active sessions is not returned. Example: `['U1234']`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_unauthorized` | The token owner isn't authorized to list sessions. |
| `bots_not_allowed` | This method doesn't list bot sessions. |
| `feature_not_enabled` | Only Enterprise customers can use this method. |
| `internal_error` | Processing the request failed internally; please retry. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `invalid_auth` | The supplied token has no access to this endpoint. |
| `not_an_admin` | The token owner is not an Org Owner or Admin. |
| `restricted_action` | The token's owner lacks Org Owner or Admin status. |
| `unknown_method` | This method cannot currently be used. |
| `user_not_found` | An error occurred while finding the requested user. |

## Notes

- Users who have no session settings are left out of the response.
- Settings are changed with `admin.users.session.setSettings`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
