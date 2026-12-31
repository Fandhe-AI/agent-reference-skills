---
source: https://docs.slack.dev/reference/methods/admin.conversations.bulkSetProperties
---

# admin.conversations.bulkSetProperties

Sets a property on multiple channels at once.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.bulkSetProperties
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.bulkSetProperties` |
| JavaScript (Bolt) | `app.client.admin.conversations.bulkSetProperties` |
| Python (Bolt) | `app.client.admin_conversations_bulkSetProperties` |
| Java (Bolt) | `app.client().adminConversationsBulkSetProperties` |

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
| `channel_ids` | array | yes | — | Array of 1 to 100 IDs of the channels that receive the property. |
| `property` | string | yes | — | Channel property as a key-value pair. Only one property may be changed per call. Example: `{"exclude_from_slack_ai": true }`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `action_already_in_progress` | Another bulk action request is still running. |
| `disallowed_action` | This channel type doesn't allow setting this property. |
| `feature_not_enabled` | The feature is not enabled. |
| `internal_error` | Something unexpected happened; retry shortly. |
| `invalid_arguments` | The property argument is not a valid JSON object for a channel property. |
| `no_valid_channels` | Every channel passed in is invalid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `property_not_allowed` | The given property cannot be updated. |
| `restricted_action` | The user lacks permission for this action. |
| `restricted_plan_level` | The API is limited to Enterprise+ customers. |
| `too_many_properties` | Update only one channel property per call. |
| `two_factor_setup_required` | Two-factor authentication must be configured. |

## Notes

- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
