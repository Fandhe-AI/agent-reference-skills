---
source: https://docs.slack.dev/reference/methods/admin.emoji.add
---

# admin.emoji.add

Adds a custom emoji across an Enterprise organization.

## Signature / Usage

```http
GET https://slack.com/api/admin.emoji.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.emoji.add` |
| JavaScript (Bolt) | `app.client.admin.emoji.add` |
| Python (Bolt) | `app.client.admin_emoji_add` |
| Java (Bolt) | `app.client().adminEmojiAdd` |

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
| `name` | string | yes | — | Emoji name, lower-case letters only. Surrounding colons (`:myemoji:`) are optional. |
| `url` | string | no | — | URL of the image file for the emoji; square, transparent-background images under 128KB work best. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `emoji_limit_reached` | The emoji limit is reached, so none can be added. |
| `error_bad_format` | The supplied image data is invalid. |
| `error_bad_name_i18n` | The `name` value is invalid. |
| `error_bad_upload` | The image upload failed. |
| `error_bad_wide` | The image's width or height exceeds the limit. |
| `error_lower_case_names_only` | Emoji names cannot contain capital letters. |
| `error_missing_name` | `name` is empty or was not provided. |
| `error_name_taken` | The `name` value is already in use. |
| `error_name_taken_i18n` | The `name` value is already in use. |
| `error_no_image` | The image data sent was empty. |
| `error_too_big` | The image file exceeds the size limit. |
| `failed_to_add_emoji` | The emoji could not be added. |
| `failed_to_fetch_active_team` | The org needs at least one active team but has none. |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `no_image_uploaded` | The request contained no image data. |
| `not_an_admin` | Only org owners or Admins have access to this method. |
| `not_an_enterprise` | The workspace is neither an Enterprise organization nor an Enterprise+ workspace with Admin API access. |
| `ratelimited` | Too many API calls were made within the period. |
| `resized_but_still_too_large` | Even after resizing, the image is too large. |
| `too_many_frames` | The image's frame count is too high. |

## Notes

- Needs an org-wide install by an Enterprise org admin or owner, not a single-workspace install.
- The installer must also have the Channel Management role with Public and Private channel access, else `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.emoji methods](./README.md)
- [Scopes](../../scopes/README.md)
