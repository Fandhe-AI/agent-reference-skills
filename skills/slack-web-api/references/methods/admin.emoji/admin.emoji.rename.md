---
source: https://docs.slack.dev/reference/methods/admin.emoji.rename
---

# admin.emoji.rename

Renames a custom emoji across an Enterprise organization.

## Signature / Usage

```http
GET https://slack.com/api/admin.emoji.rename
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.emoji.rename` |
| JavaScript (Bolt) | `app.client.admin.emoji.rename` |
| Python (Bolt) | `app.client.admin_emoji_rename` |
| Java (Bolt) | `app.client().adminEmojiRename` |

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
| `name` | string | yes | — | Current name of the emoji; surrounding colons (`:myemoji:`) are optional. |
| `new_name` | string | yes | — | New name for the emoji. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_resolve_alias` | Resolving the alias emoji failed. |
| `error_bad_name_i18n` | The `new_name` value is invalid. |
| `error_invalid_emoji_to_rename` | The `name` value is invalid. |
| `error_missing_name` | `name` is empty or was not provided. |
| `error_name_taken` | The `name` value is already in use. |
| `error_name_taken_i18n` | Another emoji in the international set already uses this name; emoji names must be unique. |
| `failed_to_fetch_active_team` | The org needs at least one active team but has none. |
| `failed_to_rename_emoji` | Renaming the emoji failed. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |

## Notes

- Requires installation on the entire org by an Enterprise org admin or owner.
- An installer lacking the Channel Management role with access to Public and Private channels gets `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.emoji methods](./README.md)
- [Scopes](../../scopes/README.md)
