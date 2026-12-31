---
source: https://docs.slack.dev/reference/methods/chat.startStream
---

# chat.startStream

Starts a streaming message.

## Signature / Usage

```http
POST https://slack.com/api/chat.startStream
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.startStream` |
| JavaScript (Bolt) | `app.client.chat.startStream` |
| Python (Bolt) | `app.client.chat_startStream` |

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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Encoded ID of the channel, thread or DM. |
| `chunks` | array | no | — | Array of streaming chunks: markdown text, task update, plan update or blocks chunk objects. |
| `markdown_text` | string | no | — | Markdown-formatted message text, limited to 12,000 characters. Example: `**This is bold text**`. |
| `thread_ts` | string | no | — | `ts` of the message to reply to. Omitting it, or passing `"0"`, streams a top-level message; allowed only where the whole channel is one session (such as Slack Code), else `invalid_thread_ts`. Example: `1721609600.123456`. |
| `recipient_user_id` | — | no | — | Encoded ID of the user who receives the streamed text; required when streaming to channels. |
| `recipient_team_id` | string | no | — | Encoded ID of the receiving user's team; required when streaming to channels. Example: `T0123456789`. |
| `task_display_mode` | string | no | `timeline` | How tasks are shown: `timeline` (default) puts individual task cards between the streamed text and hides `pending` tasks; `plan` groups them in a plan block. Values: `timeline`, `plan`. Example: `plan`. |
| `icon_emoji` | string | no | — | Emoji used as the message icon; takes precedence over `icon_url`. Example: `:chart_with_upwards_trend:`. |
| `icon_url` | string | no | — | Image URL used as the message icon. Example: `http://lorempixel.com/48/48`. |
| `username` | string | no | — | Bot username to display. Example: `My Bot`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `app_access_restricted` | The user isn't permitted to use this app. |
| `cannot_provide_both_markdown_text_and_chunks` | Send either `markdown_text` or `chunks`, not both. |
| `cannot_reply_to_message` | Threaded replies aren't allowed on this message type. |
| `channel_not_found` | An invalid `channel` was passed. |
| `channel_type_not_supported` | This channel type isn't supported. |
| `duplicate_channel_not_found` | The channel tied to `client_msg_id` is invalid. |
| `duplicate_message_not_found` | No duplicate message is associated with `client_msg_id`. |
| `ekm_access_denied` | Sending to this channel has been disabled by admins, so the message was not delivered. |
| `invalid_blocks` | The message's blocks are invalid. |
| `invalid_blocks_format` | `blocks` is invalid JSON or does not follow Block Kit syntax. |
| `invalid_chunks` | The message's chunks are invalid. |
| `invalid_metadata_format` | The metadata format is not valid. |
| `invalid_metadata_schema` | The metadata schema is not valid. |
| `is_archived` | The channel is archived. |
| `message_limit_exceeded` | The team's members are sending too many messages; see https://slack.com/help/articles/115002422943-Usage-limits-for-free-workspaces for limits. |
| `messages_tab_disabled` | The app's Messages tab is turned off. |
| `messaging_processing_failed` | The message could not be processed. |
| `metadata_must_be_sent_from_app` | Posting or updating message metadata requires an app-level token. |
| `metadata_too_large` | The metadata is over the size limit. |
| `missing_recipient_team_id` | The recipient team ID is missing. |
| `missing_recipient_user_id` | The recipient user ID is missing. |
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
| `team_not_found` | Happens with an org-wide token when `channel_name` is passed where `channel_id` is needed. |
| `user_not_found` | The user was not found. |

### Warnings

| Code | Meaning |
| --- | --- |
| `message_truncated` | Keep a message's `text` to 40,000 characters at most; very long messages are truncated. |

## Notes

- Continue with `chat.appendStream` and end with `chat.stopStream`; only the app that started the stream may (else `message_not_owned_by_app`). Unfurling is off. Do not mix `markdown_text` and `chunks` in one stream (`streaming_mode_mismatch`).
- A stream lasts at most 10 minutes in total; appends do not extend it. On timeout Slack saves the content, marks unfinished (`pending`/`in_progress`) tasks as `error` and makes an agent session `active` if this stream created it; later append or stop calls get `message_not_in_streaming_state`.
- Per stream, across all calls: 12,000 characters of markdown text (`msg_too_long`); 50 unique task `id`s (extras dropped with a warning, updates still apply); 50 sources per task (`invalid_arguments`).
- Task `details` and `output` allow 12,000 characters each; an oversized field is silently omitted. 50 blocks per message via `chunks` (extras dropped with a warning; replacing a `block_id` does not count). Other block, task and plan size limits give `msg_too_long`.
- For long responses, stop the stream and start a new one in the same thread, passing `session_status` as `processing` to `chat.stopStream`; each has its own limits. For work longer than the timeout, use `chat.postMessage`.
- Task states are `pending`, `in_progress`, `complete` and `error`. Chunk types: `markdown_text`, `task_update`, `plan_update` (plan title) and `blocks`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
