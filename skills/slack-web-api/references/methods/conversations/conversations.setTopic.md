---
source: https://docs.slack.dev/reference/methods/conversations.setTopic
---

# conversations.setTopic

Changes the topic of a conversation.

## Signature / Usage

```http
POST https://slack.com/api/conversations.setTopic
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.setTopic` |
| JavaScript (Bolt) | `app.client.conversations.setTopic` |
| Python (Bolt) | `app.client.conversations_setTopic` |
| Java (Bolt) | `app.client().conversationsSetTopic` |

Example success response:

```json
{
  "ok": true,
  "channel": {
    "id": "C12345678",
    "name": "tips-and-tricks",
    "is_channel": true,
    "is_group": false,
    "is_im": false,
    "is_mpim": false,
    "is_private": false,
    "created": 1649195947,
    "is_archived": false,
    "is_general": false,
    "unlinked": 0,
    "name_normalized": "tips-and-tricks",
    "is_shared": false,
    "is_frozen": false,
    "is_org_shared": false,
    "is_pending_ext_shared": false,
    "pending_shared": [],
    "parent_conversation": null,
    "creator": "U12345678",
    "is_ext_shared": false,
    "shared_team_ids": [
      "T12345678"
    ],
    "pending_connected_team_ids": [],
    "is_member": true,
    "last_read": "1649869848.627809",
    "latest": {
      "type": "message",
      "subtype": "channel_topic",
      "ts": "1649952691.429799",
      "user": "U12345678",
      "text": "set the channel topic: Apply topically for best effects",
      "topic": "Apply topically for best effects"
    },
    "unread_count": 1,
    "unread_count_display": 0,
    "topic": {
      "value": "Apply topically for best effects",
      "creator": "U12345678",
      "last_set": 1649952691
    },
    "purpose": {
      "value": "",
      "creator": "",
      "last_set": 0
    },
    "previous_names": []
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `channels:write.topic`, `groups:write.topic`, `mpim:write.topic`, `im:write.topic`, `channels:manage`, `groups:write`, `im:write`, `mpim:write` |
| User token scopes | `channels:write.topic`, `groups:write.topic`, `mpim:write.topic`, `im:write.topic`, `channels:write`, `groups:write`, `im:write`, `mpim:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Conversation whose topic is set. |
| `topic` | string | yes | — | New topic text; formatting and linkification are not supported. Example: `Apply topically for best effects`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `is_archived` | The channel is archived. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `not_in_channel` | The authenticated user is not a channel member. |
| `too_long` | The topic exceeds 250 characters. |
| `user_is_restricted` | The user is restricted, so the topic cannot be set. |

## Notes

- The caller must be a member of the conversation.
- Some conversation types do not support setting a topic.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
