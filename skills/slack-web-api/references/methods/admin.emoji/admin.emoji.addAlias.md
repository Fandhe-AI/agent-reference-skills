---
source: https://docs.slack.dev/reference/methods/admin.emoji.addAlias
---

# admin.emoji.addAlias

Creates an emoji alias that applies organization-wide in Enterprise.

## Signature / Usage

```http
GET https://slack.com/api/admin.emoji.addAlias
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.emoji.addAlias` |
| JavaScript (Bolt) | `app.client.admin.emoji.addAlias` |
| Python (Bolt) | `app.client.admin_emoji_addAlias` |
| Java (Bolt) | `app.client().adminEmojiAddAlias` |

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
| `name` | string | yes | — | Alias to create; surrounding whitespace and colons are trimmed automatically. |
| `alias_for` | string | yes | — | Name of the emoji being aliased; surrounding whitespace and colons are trimmed automatically. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `emoji_limit_reached` | The emoji limit is reached, so none can be added. |
| `error_bad_name_i18n` | The `name` value is invalid. |
| `error_invalid_alias` | The `alias_for` value refers to nothing that exists. |
| `error_missing_name` | `name` is empty or was not provided. |
| `error_name_taken` | The `name` value is already in use. |
| `error_name_taken_i18n` | Another emoji in the international set already uses this name; emoji names must be unique. |
| `failed_to_alias_emoji` | The emoji could not be aliased. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `no_alias_selected` | The `alias_for` value is not valid. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |

## Notes

- The app must be installed on the entire org by an Enterprise org admin or owner.
- That installer also needs the Channel Management role (Public and Private channel access), or installation returns `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.emoji methods](./README.md)
- [Scopes](../../scopes/README.md)
