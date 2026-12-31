---
source: https://docs.slack.dev/reference/methods/chat.update
---

# chat.update

Updates a message in a channel.

## Signature / Usage

```http
POST https://slack.com/api/chat.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.update` |
| JavaScript (Bolt) | `app.client.chat.update` |
| Python (Bolt) | `app.client.chat_update` |
| Java (Bolt) | `app.client().chatUpdate` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "ts": "1401383885.000061",
  "text": "Updated text you carefully authored",
  "message": {
    "text": "Updated text you carefully authored",
    "user": "U34567890"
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
| `channel` | string | yes | — | Channel holding the message. For DMs pass the DM ID (starts with `D`), not a user ID (`U` or `W`). |
| `ts` | string | yes | — | Timestamp of the message to update. Example: `"1405894322.002768"`. |
| `as_user` | — | no | — | `true` updates as the authed user; bot users count as authed users. Example: `true`. |
| `attachments` | — | no | — | Structured attachments as a JSON array, sent URL-encoded. Example: `[{"pretext": "pre-hello", "text": "text-world"}]`. |
| `unfurled_attachments` | — | no | — | Structured attachments as a JSON array, sent URL-encoded. Example: `[{"pretext": "pre-hello", "text": "text-world"}]`. |
| `blocks` | — | no | — | Structured blocks as a JSON array, sent URL-encoded. Example: `[{"type": "section", "text": {"type": "plain_text", "text": "Hello world"}}]`. |
| `markdown_text` | string | no | — | Message text in markdown, up to 12,000 characters. Should not be combined with `blocks` or `text`. Example: `**This is bold text**`. |
| `metadata` | — | no | — | URL-encoded JSON with `event_type` and `event_payload`. Omit to keep existing metadata; pass an empty object to remove it. Any app or user in the workspace can access it. Example: `{"event_type": "task_created", "event_payload": { "id": "11223", "title": "Redesign Homepage"}}`. |
| `link_names` | — | no | — | Finds and links channel names and usernames. Default `none`; omitting it overwrites the message's original value with `none`. Example: `true`. |
| `parse` | — | no | — | Controls how the message is treated; accepts `none` or `full`. Unlike `chat.postMessage` the default is `client`, and omitting it overwrites the original value with `client`. Example: `none`. |
| `text` | — | no | — | Message text. Its role, and whether it is required, depend on the other fields in the call. Example: `Hello world`. |
| `reply_broadcast` | boolean | no | `false` | Broadcasts an existing thread reply so everyone in the conversation sees it. Example: `true`. |
| `file_ids` | array | no | — | Array of new file IDs to send with the message. Example: `F013GKY52QK,F013GL22D0T or ["F013GKY52QK","F013GL22D0T"]`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `as_user_not_supported` | Workspace apps can't use the `as_user` parameter. |
| `block_mismatch` | Non-rich-text blocks can't replace rich-text blocks. |
| `blocked_file_type` | Uploading files of this type is turned off by an admin. |
| `cant_broadcast_message` | This message can't be broadcast. |
| `cant_update_message` | The authenticated user may not update this message. |
| `channel_not_found` | An invalid `channel` was passed. |
| `edit_window_closed` | Team message edit settings block editing this message. |
| `external_channel_migrating` | The message cannot be updated for now because its channel is migrating. |
| `file_deleted` | The file to be shared has been deleted. |
| `file_is_deleted` | The file has been deleted. |
| `file_not_found` | At least one of the given file IDs was not found. |
| `file_share_limit_reached` | The file's share limit has been reached. |
| `invalid_attachments` | The attachments are invalid. |
| `invalid_blocks` | The blocks are not valid for the requesting user. |
| `invalid_blocks_format` | The `blocks` array is invalid JSON or does not follow Block Kit syntax. |
| `invalid_channel_id` | The `channel` value is not a valid channel ID. |
| `invalid_metadata_format` | The metadata format is not valid. |
| `invalid_metadata_schema` | The metadata schema is not valid. |
| `is_inactive` | Messages in a frozen, archived, or deleted channel cannot be edited. |
| `markdown_text_conflict` | Markdown text cannot be combined with `blocks` or `text`. |
| `max_file_sharing_exceeded` | Too many files were shared, beyond the allowed maximum. |
| `message_limit_exceeded` | Too many messages are being sent on this team (details: https://slack.com/help/articles/115002422943-Usage-limits-for-free-workspaces). |
| `message_not_found` | No message has the requested timestamp. |
| `metadata_must_be_sent_from_app` | Posting or updating message metadata requires an app-level token. |
| `metadata_too_large` | The metadata is over the size limit. |
| `msg_too_long` | The `text` field is limited to 4,000 characters. |
| `no_dual_broadcast_content_update` | An old reply cannot be broadcast and have its content changed in one call. |
| `no_text` | The message has no text. |
| `posting_to_channel_denied` | Messages in this channel cannot have files or images added, including `image_url`/`thumb_url` attachments and `image` blocks (e.g. GIFs); remove them and retry. |
| `slack_connect_blocked_file_type` | Certain file extensions cannot be uploaded in Slack Connect messages. |
| `slack_connect_canvas_sharing_blocked` | An admin disabled sharing canvas links in Slack Connect messages. |
| `slack_connect_clip_sharing_blocked` | An admin disabled Clip uploads in Slack Connect channels. |
| `slack_connect_file_link_sharing_blocked` | An admin disabled Slack file sharing in Slack Connect messages. |
| `slack_connect_file_upload_sharing_blocked` | An admin disabled file uploads in Slack Connect messages. |
| `streaming_state_conflict` | Editing is blocked while the message is still streaming text. |
| `team_not_found` | No team was found for the message and channel. |
| `too_many_attachments` | A message allows at most 100 attachments. |
| `unable_to_share_files` | File sharing failed. |
| `update_failed` | The update failed internally. |

### Warnings

| Code | Meaning |
| --- | --- |
| `message_truncated` | Keep a message's `text` to 40,000 characters at most; very long messages are truncated. |
| `some_files_not_deleted` | Some files were not deleted for lack of permission and remain attached to the message. |

## Notes

- Ephemeral messages cannot be updated. New apps can use it with `chat:write` and a bot or user token. Some parameters behave differently from `chat.postMessage`.
- Only messages posted by the authenticated user (for a bot, its own messages) can be updated; other message types return `cant_update_message`.
- Slack renders from `blocks` when present, using `text` only for notifications. Sending `text` without `blocks` removes old blocks; omitting both keeps them; an empty array removes them.
- Omitted `attachments` are kept, and an empty array removes them; the field is required when `text` is not sent.
- Updates that use `blocks` show no `edited` flag; updates using `text` do.
- The response returns the updated `text`, `channel` and timestamp. Call `chat.update` again whenever the state of an interactive message changes.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
