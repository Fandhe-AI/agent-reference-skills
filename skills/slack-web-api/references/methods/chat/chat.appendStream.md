---
source: https://docs.slack.dev/reference/methods/chat.appendStream
---

# chat.appendStream

Appends text to an active streaming message.

## Signature / Usage

```http
POST https://slack.com/api/chat.appendStream
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.appendStream` |
| JavaScript (Bolt) | `app.client.chat.appendStream` |
| Python (Bolt) | `app.client.chat_appendStream` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "ts": "1503435956.000247"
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
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Encoded ID of the channel, private group or DM. |
| `ts` | — | yes | — | `ts` of the message being streamed. |
| `chunks` | array | no | — | Array of streaming chunks, containing markdown text or task updates. |
| `markdown_text` | string | no | — | Markdown-formatted text to add to what the message has received so far; limit 12,000 characters. Example: `**This is bold text**`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `as_user_not_supported` | Workspace apps can't use the `as_user` parameter. |
| `cannot_provide_both_markdown_text_and_chunks` | Send either `markdown_text` or `chunks`, not both. |
| `channel_not_found` | An invalid `channel` was passed. |
| `channel_type_not_supported` | This channel type isn't supported. |
| `duplicate_channel_not_found` | The channel tied to `client_msg_id` is invalid. |
| `duplicate_message_not_found` | No duplicate message is associated with `client_msg_id`. |
| `ekm_access_denied` | Sending to this channel has been disabled by admins, so the message was not delivered. |
| `invalid_blocks` | The message's blocks are invalid. |
| `invalid_chunks` | The message's chunks are invalid. |
| `invalid_metadata_format` | The metadata format is not valid. |
| `invalid_metadata_schema` | The metadata schema is not valid. |
| `is_archived` | The channel is archived. |
| `markdown_text_or_chunks_required` | Pass either `markdown_text` or `chunks`. |
| `markdown_text_required` | The required field `markdown_text` is missing. |
| `message_limit_exceeded` | The team's members are sending too many messages; see https://slack.com/help/articles/115002422943-Usage-limits-for-free-workspaces for limits. |
| `message_not_found` | The message could not be found. |
| `message_not_in_streaming_state` | The message is not currently in the streaming state. |
| `message_not_owned_by_app` | The app does not own this message. |
| `messages_tab_disabled` | The app's Messages tab is turned off. |
| `messaging_processing_failed` | The message could not be processed. |
| `metadata_must_be_sent_from_app` | Posting or updating message metadata requires an app-level token. |
| `metadata_too_large` | The metadata is over the size limit. |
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
| `stopped_by_user` | The user stopped the streaming message, so further appends are rejected. |
| `streaming_mode_mismatch` | Appends must use the same mode that started the stream: `markdown_text` with `markdown_text`, `chunks` with `chunks`. |
| `team_not_found` | Happens with an org-wide token when `channel_name` is passed where `channel_id` is needed. |
| `too_many_attachments` | A message allows at most 100 attachments. |
| `too_many_contact_cards` | A message allows at most 10 contact cards. |

### Warnings

| Code | Meaning |
| --- | --- |
| `message_truncated` | Keep a message's `text` to 40,000 characters at most; very long messages are truncated. |

## Notes

- The stream is opened with `chat.startStream` and ended with `chat.stopStream`. The Python and Node Slack SDKs offer helpers for the `chat.*Stream` methods.
- `chunks` accepts `markdown_text` (markdown text), `task_update` (timeline-style task progress), `plan_update` (plan title) and `blocks` objects.
- A `blocks` array holds at most 50 blocks. Blocks beyond 50 sent via `chunks` are dropped and the API warns.
- Appending does not extend the stream's 10-minute timeout. Limits such as 12,000 characters of markdown text apply to the whole stream, not per call; see `chat.startStream`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
