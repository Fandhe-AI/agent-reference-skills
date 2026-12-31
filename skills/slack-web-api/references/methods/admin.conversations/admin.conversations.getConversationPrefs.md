---
source: https://docs.slack.dev/reference/methods/admin.conversations.getConversationPrefs
---

# admin.conversations.getConversationPrefs

Returns the posting, threading and related preferences of a public or private channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.getConversationPrefs
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.getConversationPrefs` |
| JavaScript (Bolt) | `app.client.admin.conversations.getConversationPrefs` |
| Python (Bolt) | `app.client.admin_conversations_getConversationPrefs` |
| Java (Bolt) | `app.client().adminConversationsGetConversationPrefs` |

Example success response:

```json
{
  "ok": true,
  "prefs": {
    "who_can_post": {
      "type": "admin",
      "user": "U1234"
    },
    "can_thread": {
      "type": "admin, owner",
      "user": "U1234,U5678"
    }
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | — | yes | — | ID of the channel whose preferences to fetch. Example: `C12345`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | `channel_id` is invalid, or its channel is in another workspace and not shared with the token's workspace. |
| `channel_type_not_supported` | The supplied `channel_id` was a DM, an MPDM or 'general'. |
| `could_not_get_conversation_prefs` | Getting the channel's conversation preferences failed. |
| `feature_not_enabled` | The supplied token has no access to this method. |
| `missing_scope` | Required scopes are absent from the provided token. |
| `not_an_admin` | The token is not tied to an Org Admin or Owner. |
| `not_an_enterprise` | Only an Enterprise organization may call this endpoint. |
| `restricted_action` | A workspace preference blocks the authenticated user from listing preferences. |
| `target_team_not_on_org` | `target_team` is outside the organization. |

## Notes

- `who_can_post` and `can_thread` may carry a `type` (`admin` in the sample response, `admins` in the usage text) naming a class of users, and may also list specific users by ID.
- `can_huddle` (whether a huddle can be started) may also be returned.
- If `enable_at_channel` or `enable_at_here` is absent, that mention is enabled. Both govern everyone mentions in the general channel, which are allowed when the prefs are absent there.
- Enterprise org admin or owner must install the app org-wide, not on one workspace. The installer needs the Channel Management role with access to Public and Private channels, else install fails with `not_allowed`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
