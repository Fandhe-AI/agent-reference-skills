---
source: https://docs.slack.dev/reference/methods/admin.conversations.rename
---

# admin.conversations.rename

Renames a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.rename
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.rename` |
| JavaScript (Bolt) | `app.client.admin.conversations.rename` |
| Python (Bolt) | `app.client.admin_conversations_rename` |
| Java (Bolt) | `app.client().adminConversationsRename` |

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
| `channel_id` | — | yes | — | ID of the channel to rename. Example: `C12345`. |
| `name` | string | yes | — | The new channel name. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The `channel_id` value is invalid. |
| `channel_type_not_supported` | The supplied `channel_id` was a DM, an MPDM or 'general'. |
| `could_not_rename_channel` | Renaming the channel failed. |
| `default_org_wide_channel` | Renaming the default org-wide channel isn't allowed. |
| `external_channel_migrating` | An externally shared channel cannot be renamed while it is migrating. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `invalid_name_maxlength` | The channel name is too long. |
| `name_taken` | The channel's name is in use elsewhere. |
| `not_supported` | This channel type cannot be renamed with this method. |
| `restricted_action` | A workspace preference blocks the authenticated user from renaming channels. |

## Notes

- Install the app org-wide as an Enterprise org admin or owner; a workspace-level install is not enough.
- Without the Channel Management role (with Public and Private channel access), the installing admin receives `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
