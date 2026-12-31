---
source: https://docs.slack.dev/reference/methods/apps.user.connection.bulkUpdate
---

# apps.user.connection.bulkUpdate

Sets the connection status between an app and many users in a single call.

## Signature / Usage

```http
POST https://slack.com/api/apps.user.connection.bulkUpdate
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api apps.user.connection.bulkUpdate` |
| JavaScript (Bolt) | `app.client.apps.user.connection.bulkUpdate` |
| Python (Bolt) | `app.client.apps_user_connection_bulkUpdate` |
| Java (Bolt) | `app.client().appsUserConnectionBulkUpdate` |

Example success response:

```json
{
  "ok": true,
  "changed_user_ids": [
    "U01ABCDEF"
  ],
  "failures": [
    {
      "user_id": "U09ZZZZZZ",
      "error": "user_not_found"
    }
  ]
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
| `connected_user_ids` | array | no | — | IDs of users connected to the app (1 to 1000). At least one of this or `disconnected_user_ids` is required; the two together are capped at 1000. |
| `disconnected_user_ids` | array | no | — | IDs of users not connected to the app (1 to 1000). At least one of this or `connected_user_ids` is required; the two together are capped at 1000. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_not_found` | No such app was found. |
| `internal_error` | Writing the connection statuses failed and no user was notified, so retry the entire call. |
| `invalid_auth` | This endpoint is not accessible with the token. |
| `no_user_ids` | Pass at least one of `connected_user_ids` or `disconnected_user_ids`. |
| `too_many_users` | `connected_user_ids` plus `disconnected_user_ids` exceed 1000; split the sync into smaller batches. |

## Notes

- Typically used to backfill existing users; at most 1,000 users across `connected_user_ids` and `disconnected_user_ids` combined.
- Safe to rerun: users already in the requested state are omitted from `changed_user_ids`. Check `failures` for users whose update did not fully succeed.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [apps methods](./README.md)
- [Scopes](../../scopes/README.md)
