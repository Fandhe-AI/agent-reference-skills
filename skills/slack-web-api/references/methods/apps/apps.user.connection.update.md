---
source: https://docs.slack.dev/reference/methods/apps.user.connection.update
---

# apps.user.connection.update

Sets the connection status between a user and an app.

## Signature / Usage

```http
POST https://slack.com/api/apps.user.connection.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.user.connection.update` |
| JavaScript (Bolt) | `app.client.apps.user.connection.update` |
| Python (Bolt) | `app.client.apps_user_connection_update` |
| Java (Bolt) | `app.client().appsUserConnectionUpdate` |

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
| `user_id` | string | yes | — | ID of the user whose connection status changes. Example: `U12345678`. |
| `status` | string | yes | — | Status to set for the user. Values: `connected`, `disconnected`. Example: `connected`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | No such app was found. |
| `app_not_subscribed` | The app isn't subscribed to the events it requires. |
| `internal_error` | Writing the connection status failed; retry. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `missing_scope` | Required scopes are absent from the provided token. |
| `user_not_found` | The `user_id` value is invalid. |

## Notes

- Call on every connection change, including ones made outside Slack. Clients are notified only on real changes, so repeating a status is harmless.
- Requires standardized app authentication to be on, or a `user_connection` event subscription (as Enterprise Search apps use); otherwise `app_not_subscribed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
