---
source: https://docs.slack.dev/reference/methods/admin.conversations.archive
---

# admin.conversations.archive

Archives a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.archive
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.archive` |
| JavaScript (Bolt) | `app.client.admin.conversations.archive` |
| Python (Bolt) | `app.client.admin_conversations_archive` |
| Java (Bolt) | `app.client().adminConversationsArchive` |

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
| `channel_id` | — | yes | — | Channel that will be archived. Example: `C12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `already_archived` | This channel is archived already. |
| `cant_archive_general` | The 'general' channel can't be archived. |
| `channel_not_found` | `channel` is invalid, or its channel is in another workspace and not shared with the token's workspace. |
| `channel_type_not_supported` | `channel` pointed to an MPDM, DM or the 'general' channel. |
| `could_not_archive_channel` | Archiving the provided channel failed. |
| `default_org_wide_channel` | Archiving the default org-wide channel isn't allowed. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `restricted_action` | A workspace preference blocks the authenticated user from archiving this particular channel. |
| `target_team_not_on_org` | `target_team` is outside the organization. |

## Notes

- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
