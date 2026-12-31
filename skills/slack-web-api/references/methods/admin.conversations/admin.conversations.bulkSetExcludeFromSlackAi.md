---
source: https://docs.slack.dev/reference/methods/admin.conversations.bulkSetExcludeFromSlackAi
---

# admin.conversations.bulkSetExcludeFromSlackAi

Sets Slack AI exclusion for multiple channels at once.

## Signature / Usage

```http
GET https://slack.com/api/admin.conversations.bulkSetExcludeFromSlackAi
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.bulkSetExcludeFromSlackAi` |
| JavaScript (Bolt) | `app.client.admin.conversations.bulkSetExcludeFromSlackAi` |
| Python (Bolt) | `app.client.admin_conversations_bulkSetExcludeFromSlackAi` |
| Java (Bolt) | `app.client().adminConversationsBulkSetExcludeFromSlackAi` |

Example success response:

```json
{
  "ok": true,
  "bulk_action_id": "Ab123456",
  "not_added": [
    {
      "channel_id": "C12346",
      "error": "invalid_channel"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_ids` | array | yes | — | Array of 1 to 100 IDs of channels to exclude from Slack AI. Example: `["C12345", "C98765"]`. |
| `exclude` | boolean | yes | — | Controls whether Slack AI should exclude these channels. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `action_already_in_progress` | Another bulk action request is still running. |
| `disallowed_action` | DMs and MPDMs don't allow setting this property. |
| `internal_error` | Something unexpected happened; retry shortly. |
| `no_valid_channels` | Every channel passed in is invalid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `restricted_action` | The user lacks permission for this action. |
| `restricted_plan_level` | Only Enterprise+ customers can exclude channels from Slack AI. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |
| `unsupported_environment_variant` | This environment does not support excluding channels from Slack AI. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
