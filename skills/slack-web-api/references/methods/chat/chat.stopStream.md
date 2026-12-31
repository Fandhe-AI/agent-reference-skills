---
source: https://docs.slack.dev/reference/methods/chat.stopStream
---

# chat.stopStream

Ends a streaming message.

## Signature / Usage

```http
POST https://slack.com/api/chat.stopStream
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.stopStream` |
| JavaScript (Bolt) | `app.client.chat.stopStream` |
| Python (Bolt) | `app.client.chat_stopStream` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "ts": "1503435956.000247",
  "message": {
    "text": "Here's the final streamed message content",
    "bot_id": "B123ABC456",
    "ts": "1503435956.000247",
    "type": "message",
    "subtype": "bot_message"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `chat:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Encoded ID of the channel, private group or DM. |
| `ts` | — | yes | — | `ts` of the message being streamed. |
| `chunks` | array | no | — | Array of streaming chunks: markdown text, task update, plan update or blocks chunk objects. |
| `markdown_text` | string | no | — | Markdown-formatted message text, limited to 12,000 characters. Example: `**This is bold text**`. |
| `blocks` | — | no | — | Blocks rendered at the bottom of the finalized message. |
| `metadata` | — | no | — | URL-encoded JSON with `event_type` and `event_payload`. Any app or user in the workspace can access posted metadata. Example: `{"event_type": "task_created", "event_payload": { "id": "11223", "title": "Redesign Homepage"}}`. |
| `session_status` | string | no | `active` | Session status to apply once the stream is stopped. Values: `active`, `processing`, `suspended`, `closed`. Example: `processing`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `as_user_not_supported` | Workspace apps can't use the `as_user` parameter. |
| `attachment_payload_limit_exceeded` | The attachment payload is too large. |
| `cannot_provide_both_markdown_text_and_chunks` | Send either `markdown_text` or `chunks`, not both. |
| `cannot_reply_to_message` | Threaded replies aren't allowed on this message type. |
| `channel_not_found` | An invalid `channel` was passed. |
| `channel_type_not_supported` | The type of channel is unsupported. |
| `duplicate_channel_not_found` | The channel tied to `client_msg_id` is invalid. |
| `duplicate_message_not_found` | No duplicate message is associated with `client_msg_id`. |
| `ekm_access_denied` | Sending to this channel has been disabled by admins, so the message was not delivered. |
| `invalid_blocks` | The message's blocks are invalid. |
| `invalid_chunks` | The message's chunks are invalid. |
| `invalid_metadata_format` | The metadata format is not valid. |
| `invalid_metadata_schema` | The metadata schema is not valid. |
| `is_archived` | The channel is archived. |
| `message_limit_exceeded` | The team's members are sending too many messages; see https://slack.com/help/articles/115002422943-Usage-limits-for-free-workspaces for limits. |
| `message_not_found` | Slack did not find the message. |
| `message_not_in_streaming_state` | The target message is not in a streaming state. |
| `message_not_owned_by_app` | The app does not own this message. |
| `messages_tab_disabled` | The app's Messages tab is turned off. |
| `metadata_must_be_sent_from_app` | Posting or updating message metadata requires an app-level token. |
| `metadata_too_large` | The metadata is over the size limit. |
| `missing_file_data` | Sharing the file failed because required data was absent. |
| `msg_blocks_too_long` | The submitted blocks are too long. |
| `msg_blocks_too_many` | A message may contain at most 50 blocks. |
| `no_text` | The message has no text. |
| `not_in_channel` | User messages cannot be posted to a channel the user is not in. |
| `rate_limited` | The app has posted too many messages; see the Web API rate limit documentation. |
| `restricted_action` | A workspace preference blocks the authenticated user from posting. |
| `restricted_action_non_threadable_channel` | Thread replies cannot be posted in a `non_threadable` channel. |
| `restricted_action_read_only_channel` | No messages can be posted in a read-only channel. |
| `restricted_action_thread_locked` | Admins have locked the thread, so replies cannot be posted. |
| `restricted_action_thread_only_channel` | A thread-only channel does not accept top-level messages. |
| `slack_connect_canvas_sharing_blocked` | An admin disabled sharing Canvas files across Slack Connect communications. |
| `slack_connect_file_link_sharing_blocked` | An admin disabled Slack File sharing across Slack Connect communications. |
| `slack_connect_lists_sharing_blocked` | An admin disabled Lists sharing across Slack Connect communications. |
| `streaming_mode_mismatch` | Appends must use the same mode that started the stream: `markdown_text` with `markdown_text`, `chunks` with `chunks`. |
| `team_not_found` | Happens with an org-wide token when `channel_name` is passed where `channel_id` is needed. |
| `too_many_attachments` | A message allows at most 100 attachments. |
| `too_many_contact_cards` | A message allows at most 10 contact cards. |

### Warnings

| Code | Meaning |
| --- | --- |
| `message_truncated` | Keep a message's `text` to 40,000 characters at most; very long messages are truncated. |

## Notes

- Call it within 10 minutes of `chat.startStream`; afterwards Slack has already finalized the message and returns `message_not_in_streaming_state`.
- The `blocks` argument allows 50 blocks, counted separately from the 50 allowed via `chunks` (100 in total). They render after the content from `chunks` or `markdown_text`.
- `chunks` accepts `markdown_text`, `task_update`, `plan_update` and `blocks` objects. The Python and Node Slack SDKs have stream helpers.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
