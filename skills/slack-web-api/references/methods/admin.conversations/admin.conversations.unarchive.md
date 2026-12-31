---
source: https://docs.slack.dev/reference/methods/admin.conversations.unarchive
---

# admin.conversations.unarchive

Unarchives an archived public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.unarchive
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.unarchive` |
| JavaScript (Bolt) | `app.client.admin.conversations.unarchive` |
| Python (Bolt) | `app.client.admin_conversations_unarchive` |
| Java (Bolt) | `app.client().adminConversationsUnarchive` |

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
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | — | yes | — | ID of the channel to unarchive. Example: `C12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_archived` | The given channel isn't archived at present. |
| `channel_not_found` | `channel_id` is invalid, or its channel is in another workspace and not shared with the token's workspace. |
| `channel_type_not_supported` | `channel` referred to a DM, MPDM or the 'general' channel. |
| `could_not_unarchive_channel` | Unarchiving the channel failed. |
| `default_org_wide_channel` | Unarchiving a default org-wide channel isn't possible. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `missing_scope` | Required scopes are absent from the provided token. |
| `restricted_action` | A workspace preference blocks the authenticated user from unarchiving. |
| `target_team_not_on_org` | `target_team` is outside the organization. |

## Notes

- Only usable on Enterprise or Business+.
- An Enterprise org admin or owner must install the app on the whole organization, not one workspace.
- The installing admin needs the Channel Management role covering Public and Private channels, otherwise installation fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
