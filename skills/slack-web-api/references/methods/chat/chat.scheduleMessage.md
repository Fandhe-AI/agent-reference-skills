---
source: https://docs.slack.dev/reference/methods/chat.scheduleMessage
---

# chat.scheduleMessage

Schedules a message for future delivery to a public channel, private channel or DM.

## Signature / Usage

```http
POST https://slack.com/api/chat.scheduleMessage
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.scheduleMessage` |
| JavaScript (Bolt) | `app.client.chat.scheduleMessage` |
| Python (Bolt) | `app.client.chat_scheduleMessage` |
| Java (Bolt) | `app.client().chatScheduleMessage` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "scheduled_message_id": "Q1298393284",
  "post_at": "1562180400",
  "message": {
    "text": "Here's a message for you in the future",
    "username": "ecto1",
    "bot_id": "B123ABC456",
    "attachments": [
      {
        "text": "This is an attachment",
        "id": 1,
        "fallback": "This is an attachment's fallback"
      }
    ],
    "type": "delayed_message",
    "subtype": "bot_message"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `chat:write` |
| User token scopes | `chat:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Channel, private group or DM to send to, as an encoded ID or a name. |
| `post_at` | integer | yes | — | Unix timestamp of the future time at which to post. Example: `299876400`. |
| `as_user` | boolean | no | — | `true` posts as the authed user instead of the bot; default `false`. New Slack apps cannot use it. Example: `true`. |
| `attachments` | string | no | — | Structured attachments as a JSON array, sent URL-encoded. Example: `[{"pretext": "pre-hello", "text": "text-world"}]`. |
| `blocks` | string | no | — | Structured blocks as a JSON array, sent URL-encoded. Example: `[{"type": "section", "text": {"type": "plain_text", "text": "Hello world"}}]`. |
| `link_names` | boolean | no | — | Finds and links user groups. Individual users are no longer linked this way; use the mention syntax instead. Example: `true`. |
| `markdown_text` | string | no | — | Message text in markdown, up to 12,000 characters. Should not be combined with `blocks` or `text`. Example: `**This is bold text**`. |
| `parse` | string | no | — | Controls how the message is treated, as described for `chat.postMessage`. Values: `none`, `full`. Example: `full`. |
| `reply_broadcast` | boolean | no | — | Used with `thread_ts` to make the reply visible to everyone in the conversation; default `false`. Example: `true`. |
| `text` | string | no | — | Message text. Its role, and whether it is required, depend on the other fields in the call. Example: `Hello world`. |
| `thread_ts` | string | no | — | `ts` of the parent message, making this a reply. Use the parent's value, not a reply's. |
| `unfurl_links` | boolean | no | — | `true` enables unfurling of mainly text-based content. Example: `true`. |
| `unfurl_media` | boolean | no | — | `false` disables unfurling of media. Example: `false`. |
| `metadata` | string | no | — | URL-encoded JSON with `event_type` and `event_payload`. Any app or user in the workspace can access posted metadata. Example: `{"event_type": "task_created", "event_payload": { "id": "11223", "title": "Redesign Homepage"}}`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_not_found` | An invalid `channel` was passed. |
| `invalid_blocks` | The message's blocks are invalid. |
| `invalid_blocks_format` | `blocks` is invalid JSON or does not follow Block Kit syntax. |
| `invalid_metadata_format` | The metadata format is not valid. |
| `invalid_metadata_schema` | The metadata schema is not valid. |
| `invalid_time` | The `post_time` value is not valid. |
| `invalid_token` | The token is invalid or this method does not support it. |
| `is_archived` | The channel is archived. |
| `markdown_text_conflict` | Markdown text cannot be combined with `blocks` or `text`. |
| `message_limit_exceeded` | The team's members are sending too many messages; see https://slack.com/help/articles/115002422943-Usage-limits-for-free-workspaces for limits. |
| `messages_tab_disabled` | The app's Messages tab is turned off. |
| `metadata_must_be_sent_from_app` | Posting or updating message metadata requires an app-level token. |
| `metadata_too_large` | The metadata is over the size limit. |
| `msg_blocks_too_long` | The submitted blocks are too long. |
| `msg_too_long` | The message text exceeds the allowed length. |
| `no_text` | The message has no text. |
| `not_in_channel` | User messages cannot be posted to a channel the user is not in. |
| `posting_to_channel_denied` | Files and images cannot be posted to this channel, including `image_url`/`thumb_url` attachments and `image` blocks (e.g. GIFs); remove them and retry. |
| `rate_limited` | The app has posted too many messages; see the Web API rate limit documentation. |
| `restricted_action` | A workspace preference blocks the authenticated user from posting. |
| `restricted_action_non_threadable_channel` | Thread replies cannot be posted in a `non_threadable` channel. |
| `restricted_action_read_only_channel` | No messages can be posted in a read-only channel. |
| `restricted_action_thread_only_channel` | A thread-only channel does not accept top-level messages. |
| `restricted_too_many` | The channel has too many messages scheduled for the period; see the restrictions of the scheduling method. |
| `slack_connect_file_link_sharing_blocked` | An admin disabled Slack File sharing across Slack Connect communications. |
| `time_in_past` | `post_time` is in the past. |
| `time_too_far` | `post_time` is too far in the future. |
| `too_many_attachments` | A message allows at most 100 attachments. |

### Warnings

| Code | Meaning |
| --- | --- |
| `message_truncated` | Keep a message's `text` to 40,000 characters at most; very long messages are truncated. |

## Notes

- Known bug: a scheduled message that uses the `metadata` parameter will not post.
- The response has a `scheduled_message_id`; use it with `chat.deleteScheduledMessage` to cancel before sending. List pending ones with `chat.scheduledMessages.list`.
- A `post_at` in the past is rejected, and so is one more than 120 days ahead (`time_too_far`).
- Scheduling more than 30 messages to post to one channel within a 5-minute window returns `restricted_too_many`.
- Formatting, threading and rate limit details are the same topics documented under `chat.postMessage`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
