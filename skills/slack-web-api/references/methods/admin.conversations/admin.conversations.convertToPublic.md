---
source: https://docs.slack.dev/reference/methods/admin.conversations.convertToPublic
---

# admin.conversations.convertToPublic

Turns a private channel into a public one.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.convertToPublic
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.convertToPublic` |
| JavaScript (Bolt) | `app.client.admin.conversations.convertToPublic` |
| Python (Bolt) | `app.client.admin_conversations_convertToPublic` |
| Java (Bolt) | `app.client().adminConversationsConvertToPublic` |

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
| `channel_id` | — | yes | — | Channel to make public. Example: `C12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The channel to convert to public wasn't found. |
| `channel_owner_restriction` | Away-side SC conversion fails because the home side is private. |
| `could_not_convert_channel` | Converting the channel to public failed. |
| `external_limited_restriction` | Away-side SC conversion fails because of Limited Access (`external_limited`, or "can only post"). |
| `feature_not_enabled` | This Organization does not have the feature enabled. |
| `invalid_user` | The `user_id` value is not valid. |
| `is_idp_managed` | An IdP-managed channel cannot be converted. |
| `missing_scope` | Either the user is not an owner or the app lacks the right scope. |
| `not_an_enterprise` | Converting a channel to public is limited to enterprises. |
| `not_supported` | This channel cannot be converted to public. |
| `restricted_action` | The user cannot make this channel public. |

## Notes

- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
