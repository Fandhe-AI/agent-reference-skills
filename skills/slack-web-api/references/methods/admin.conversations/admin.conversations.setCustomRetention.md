---
source: https://docs.slack.dev/reference/methods/admin.conversations.setCustomRetention
---

# admin.conversations.setCustomRetention

Sets a conversation's retention policy; usable by any admin.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.setCustomRetention
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.setCustomRetention` |
| JavaScript (Bolt) | `app.client.admin.conversations.setCustomRetention` |
| Python (Bolt) | `app.client.admin_conversations_setCustomRetention` |
| Java (Bolt) | `app.client().adminConversationsSetCustomRetention` |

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
| `channel_id` | string | yes | — | ID of the conversation whose retention policy is targeted. Example: `C12345678`. |
| `duration_days` | integer | yes | — | How many days messages in this conversation are retained. Example: `500`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid value was given for `channel_id`. |
| `channel_type_not_supported` | `channel_id` was a group DM, a direct message or #general. |
| `could_not_set_retention` | Setting the retention policy failed. |
| `default_org_wide_channel` | The given channel is a default org-wide one. |
| `external_channel_migrating` | This externally shared channel is currently under migration. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `invalid_duration` | Retention `duration_days` must be an integer above 0 and below 36500 (100 years). |
| `not_an_admin` | The token is not linked to an admin. |
| `not_supported` | The method does not support this channel type. |
| `restricted_action` | A team preference blocks the authenticated user from changing this channel's retention policy. |
| `retention_override_not_allowed` | The current retention policy forbids changing this channel's retention. |

## Notes

- Applies to public and private channels, DMs and MPDMs.
- The official page conflicts with itself: the usage text includes DMs and MPDMs, but the error list says group DMs and direct messages are not supported.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
