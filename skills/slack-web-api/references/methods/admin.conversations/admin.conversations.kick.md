---
source: https://docs.slack.dev/reference/methods/admin.conversations.kick
---

# admin.conversations.kick

Removes multiple users from a conversation; the admin, bulk-capable counterpart of `conversations.kick`.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.kick
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.kick` |
| JavaScript (Bolt) | `app.client.admin.conversations.kick` |
| Python (Bolt) | `app.client.admin_conversations_kick` |
| Java (Bolt) | `app.client().adminConversationsKick` |

Example success response:

```json
{
  "ok": true,
  "removed_user_ids": [
    "U12345",
    "U67890"
  ],
  "failed_user_ids": []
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
| `channel_id` | — | yes | — | ID of the conversation to remove users from. |
| `user_ids` | array | yes | — | IDs of the users to remove; between `1` and `100` items. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | `channel_id` had an invalid value; also returned for channels of another workspace that aren't shared with the token's one. |
| `channel_type_not_supported` | `channel_id` is a DM, an MPDM, or otherwise unusable with this method. |
| `external_channel_migrating` | Members cannot be removed from an externally shared channel while it is migrating. |
| `failed_for_all_users` | No user could be removed from the channel; see `failed_user_ids`. |
| `not_supported` | Members cannot be removed from this type of channel with this method. |
| `permission_denied` | The user may not remove members from the channel. |
| `restricted_action` | The user lacks channel management rights for this channel type, or a team preference blocks removing members. |
| `target_team_not_on_org` | `target_team` is outside the organization. |
| `too_many_users` | At most 100 user IDs are allowed. |

### Warnings

| Code | Meaning |
| --- | --- |
| `failed_for_some_users` | Only some users were removed from the channel; see `failed_user_ids` for the rest. |

## Notes

- A call can succeed even when some users could not be removed (for example, not in the channel); if none can be removed, an error is returned.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
