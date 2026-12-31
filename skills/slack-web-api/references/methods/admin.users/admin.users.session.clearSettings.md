---
source: https://docs.slack.dev/reference/methods/admin.users.session.clearSettings
---

# admin.users.session.clearSettings

Clears user-specific session settings (session duration and client-close behavior) for a list of users.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.session.clearSettings
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.session.clearSettings` |
| JavaScript (Bolt) | `app.client.admin.users.session.clearSettings` |
| Python (Bolt) | `app.client.admin_users_session_clearSettings` |
| Java (Bolt) | `app.client().adminUsersSessionClearSettings` |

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
| `user_ids` | array | yes | — | IDs of the users whose session settings are cleared. Example: `['U1234']`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `admin_unauthorized` | The token owner isn't authorized to clear sessions. |
| `bots_not_allowed` | Settings can't be cleared for bot users. |
| `feature_not_enabled` | Only Enterprise customers can use this method. |
| `internal_error` | Processing the request failed internally; please retry. |
| `invalid_arguments` | Required arguments are missing or invalid. |
| `invalid_auth` | The supplied token has no access to this endpoint. |
| `not_an_admin` | The token owner is not an Org Owner or Admin. |
| `unknown_method` | This method cannot currently be used. |
| `user_not_found` | An error occurred while finding one of the requested users. |

## Notes

- To apply settings rather than clear them, use `admin.users.session.setSettings`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
