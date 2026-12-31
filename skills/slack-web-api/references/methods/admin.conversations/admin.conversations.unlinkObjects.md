---
source: https://docs.slack.dev/reference/methods/admin.conversations.unlinkObjects
---

# admin.conversations.unlinkObjects

Unlinks a Salesforce record from a Slack channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.unlinkObjects
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.unlinkObjects` |
| JavaScript (Bolt) | `app.client.admin.conversations.unlinkObjects` |
| Python (Bolt) | `app.client.admin_conversations_unlinkObjects` |
| Java (Bolt) | `app.client().adminConversationsUnlinkObjects` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:manage_objects` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the Slack channel to unlink from its Salesforce record. |
| `new_name` | string | yes | — | Name to give the channel being unlinked. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The `channel` value is invalid. |
| `invalid_name_specials` | `name` has disallowed special characters or uppercase letters. |
| `name_taken` | That name cannot be used to create a channel. |
| `restricted_action` | The user has no access to perform the action. |

## Notes

- Limited to workspaces on Business+ or Enterprise plans.
- Intended for admins turning a Salesforce channel back into a regular one by removing the link between channel ID and record ID.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
