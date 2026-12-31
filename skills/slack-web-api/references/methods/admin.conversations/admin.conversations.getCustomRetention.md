---
source: https://docs.slack.dev/reference/methods/admin.conversations.getCustomRetention
---

# admin.conversations.getCustomRetention

Returns a conversation's retention policy; usable by any admin.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.getCustomRetention
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.getCustomRetention` |
| JavaScript (Bolt) | `app.client.admin.conversations.getCustomRetention` |
| Python (Bolt) | `app.client.admin_conversations_getCustomRetention` |
| Java (Bolt) | `app.client().adminConversationsGetCustomRetention` |

Example success response:

```json
{
  "ok": true,
  "is_policy_enabled": true,
  "duration_days": 70
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | ID of the conversation whose retention policy to read. Example: `C12345678`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid value was given for `channel_id`. |
| `channel_type_not_supported` | `channel_id` pointed to #general. |
| `could_not_get_retention` | Retrieving the retention policy failed. |
| `default_org_wide_channel` | The given channel is a default org-wide one. |
| `external_channel_migrating` | This externally shared channel is currently under migration. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `not_an_admin` | An org admin token is required; this one is not associated with one. |
| `not_supported` | The method does not support this channel type. |
| `restricted_action` | A team preference blocks the authenticated user from changing this channel's retention policy. |
| `retention_override_not_allowed` | The org's current retention policy forbids changing this channel's retention. |

## Notes

- Works for public and private channels, DMs and MPDMs.
- The response has `is_policy_enabled` (whether a retention policy is on) and `duration_days` (how long messages are kept, in days).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
