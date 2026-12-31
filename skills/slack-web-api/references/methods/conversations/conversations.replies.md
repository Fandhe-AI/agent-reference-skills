---
source: https://docs.slack.dev/reference/methods/conversations.replies
---

# conversations.replies

Retrieves a thread of messages from a conversation.

## Signature / Usage

```http
GET https://slack.com/api/conversations.replies
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api conversations.replies` |
| JavaScript (Bolt) | `app.client.conversations.replies` |
| Python (Bolt) | `app.client.conversations_replies` |
| Java (Bolt) | `app.client().conversationsReplies` |

Example success response:

```json
{
  "messages": [
    {
      "type": "message",
      "user": "U061F7AUR",
      "text": "island",
      "thread_ts": "1482960137.003543",
      "reply_count": 3,
      "subscribed": true,
      "last_read": "1484678597.521003",
      "unread_count": 0,
      "ts": "1482960137.003543"
    },
    {
      "type": "message",
      "user": "U061F7AUR",
      "text": "one island",
      "thread_ts": "1482960137.003543",
      "parent_user_id": "U061F7AUR",
      "ts": "1483037603.017503"
    },
    {
      "type": "message",
      "user": "U061F7AUR",
      "text": "two island",
      "thread_ts": "1482960137.003543",
      "parent_user_id": "U061F7AUR",
      "ts": "1483051909.018632"
    },
    {
      "type": "message",
      "user": "U061F7AUR",
      "text": "three for the land",
      "thread_ts": "1482960137.003543",
      "parent_user_id": "U061F7AUR",
      "ts": "1483125339.020269"
    }
  ],
  "has_more": true,
  "ok": true,
  "response_metadata": {
    "next_cursor": "bmV4dF90czoxNDg0Njc4MjkwNTE3MDkx"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `groups:history`, `im:history`, `mpim:history`, `channels:history` |
| User token scopes | `groups:history`, `im:history`, `mpim:history`, `channels:history` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the conversation containing the thread. |
| `ts` | string | yes | — | Timestamp of an existing parent message or a message in the thread, with 0 or more replies. With no replies, only that ordinary unthreaded message is returned. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `include_all_metadata` | boolean | no | — | Returns all metadata associated with messages. Example: `true`. |
| `inclusive` | boolean | no | — | Includes messages stamped exactly `oldest` or `latest`. Has no effect unless one of those timestamps is given. Example: `true`. |
| `latest` | string | no | `now` | Only messages earlier than this Unix timestamp are returned. |
| `limit` | number | no | `1000` | Maximum number of items to return. Fewer may come back even before the end of the results is reached. Example: `20`. |
| `oldest` | string | no | `0` | Lower time bound: only messages later than this Unix timestamp are returned. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | The `channel` value is missing or invalid. |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `invalid_metadata_filter_keys` | `metadata_keys_to_include` must be a valid JSON array of strings. |
| `invalid_ts_latest` | The `latest` value is not valid. |
| `invalid_ts_oldest` | The `oldest` value is not valid. |
| `list_record_comment_fetch_failed` | Fetching comments on the List record failed. |
| `method_not_supported_for_channel_type` | This kind of conversation is not supported by the method. |
| `missing_scope` | The calling token lacks required scopes for the operation. |
| `thread_not_found` | `ts` is missing or invalid. |

## Notes

- Unlisted non-Marketplace apps (installed outside their own org) get Tier 1 (1 request per minute) and `limit` max and default 15. Applies to apps created after May 29, 2025 and new installs after that date; earlier installs, internal and Marketplace apps keep Tier 3 and max 1,000.
- Cursor pagination: set `limit` under `1000` (no more than `200` recommended) and pass `response_metadata.next_cursor` back as `cursor`.
- Time pagination (usable with cursors): up to 1000 messages between `oldest` and `latest`, oldest first. If `has_more` is `true`, call again with the final message's `ts` as `oldest`, or use the cursor. Corrected from the official docs: the page says to pass it as `latest`, which would return the range already read, because results start with the earliest message.
- Messages stamped exactly `oldest` or `latest` are excluded unless `inclusive` is `true`; `inclusive` is ignored if neither is given.
- `reply_users` may contain bot IDs instead of user IDs; check the prefix or retry when user lookup fails.
- `channel_join` and `channel_leave` subtype messages cannot be threaded, so `thread_not_found` can apply to them.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
