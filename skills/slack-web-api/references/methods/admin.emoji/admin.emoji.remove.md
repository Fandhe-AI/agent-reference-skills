---
source: https://docs.slack.dev/reference/methods/admin.emoji.remove
---

# admin.emoji.remove

Removes a custom emoji across an Enterprise organization.

## Signature / Usage

```http
GET https://slack.com/api/admin.emoji.remove
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.emoji.remove` |
| JavaScript (Bolt) | `app.client.admin.emoji.remove` |
| Python (Bolt) | `app.client.admin_emoji_remove` |
| Java (Bolt) | `app.client().adminEmojiRemove` |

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
| User token scopes | `admin.teams:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `name` | string | yes | — | Name of the emoji to remove; surrounding colons (`:myemoji:`) are optional. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `emoji_not_found` | The `name` value is invalid. |
| `failed_to_remove_emoji` | The emoji could not be removed. |
| `failure_removing_emoji` | The emoji cannot be removed, possibly because it belongs to standard Unicode or Slack's default package. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |

## Notes

- Install on the whole Enterprise org (not a workspace), done by an org admin or owner.
- Installation gives `not_allowed` unless that person has the Channel Management role including Public and Private channel access.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.emoji methods](./README.md)
- [Scopes](../../scopes/README.md)
