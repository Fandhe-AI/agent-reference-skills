---
source: https://docs.slack.dev/reference/methods/admin.conversations.delete
---

# admin.conversations.delete

Deletes a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.delete` |
| JavaScript (Bolt) | `app.client.admin.conversations.delete` |
| Python (Bolt) | `app.client.admin_conversations_delete` |
| Java (Bolt) | `app.client().adminConversationsDelete` |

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
| User token scopes | `admin.conversations:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | — | yes | — | Channel that will be deleted. Example: `C12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The `channel_id` value is invalid. |
| `channel_type_not_supported` | The supplied `channel_id` was a DM, an MPDM or 'general'. |
| `could_not_delete_channel` | Channel deletion failed. |
| `default_org_wide_channel` | Deleting the default org-wide channel isn't allowed. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `missing_scope` | The token has not obtained the scopes needed for this method. |
| `not_an_admin` | The token does not belong to an Org Owner or Admin account. |
| `restricted_action` | A workspace preference blocks the authenticated user from deleting this channel. |

## Notes

- Rate limit bursts are not supported for this method.
- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
