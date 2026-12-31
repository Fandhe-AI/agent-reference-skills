---
source: https://docs.slack.dev/reference/methods/chat.postMessage
---

# chat.postMessage

Posts a message to a public channel, private channel or DM.

## Signature / Usage

```http
POST https://slack.com/api/chat.postMessage
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.postMessage` |
| JavaScript (Bolt) | `app.client.chat.postMessage` |
| Python (Bolt) | `app.client.chat_postMessage` |
| Java (Bolt) | `app.client().chatPostMessage` |

Example success response:

```json
{
  "ok": true,
  "channel": "C123ABC456",
  "ts": "1503435956.000247",
  "message": {
    "text": "Here's a message for you",
    "username": "ecto1",
    "bot_id": "B123ABC456",
    "attachments": [
      {
        "text": "This is an attachment",
        "id": 1,
        "fallback": "This is an attachment's fallback"
      }
    ],
    "type": "message",
    "subtype": "bot_message",
    "ts": "1503435956.000247"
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
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Target channel, private group or IM channel, as an encoded ID or channel name. |
| `as_user` | boolean | no | — | (Legacy) `true` posts as the authed user rather than the bot; default `false`. Classic apps only. Example: `true`. |
| `attachments` | — | no | — | Structured attachments as a JSON array, sent URL-encoded. Example: `[{"pretext": "pre-hello", "text": "text-world"}]`. |
| `blocks` | string | no | — | Structured blocks as a JSON array, sent URL-encoded. Example: `[{"type": "section", "text": {"type": "plain_text", "text": "Hello world"}}]`. |
| `current_draft_last_updated_ts` | string | no | — | Timestamp of the draft's latest update at call time; if the message is a draft, pass it to stay in sync with the server. Example: `1524523204.000192`. |
| `icon_emoji` | string | no | — | Emoji used as the message icon; takes precedence over `icon_url`. Example: `:chart_with_upwards_trend:`. |
| `icon_url` | string | no | — | URL of an image to use as the message icon. Example: `http://lorempixel.com/48/48`. |
| `link_names` | boolean | no | — | Finds and links user groups. Individual users are no longer linked this way; use the mention syntax instead. Example: `true`. |
| `markdown_text` | string | no | — | Message text in markdown, up to 12,000 characters. Should not be combined with `blocks` or `text`. Example: `**This is bold text**`. |
| `metadata` | string | no | — | URL-encoded JSON with `event_type` and `event_payload`; may also carry Work Object entity metadata. Any app or user in the workspace can access posted metadata. Example: `{"event_type": "task_created", "event_payload": { "id": "11223", "title": "Redesign Homepage"}}`. |
| `mrkdwn` | boolean | no | `true` | Set to `false` to turn off Slack markup parsing; on by default. Example: `false`. |
| `parse` | string | no | — | Controls how the message is treated. Example: `full`. |
| `reply_broadcast` | boolean | no | — | Used with `thread_ts` to make the reply visible to everyone in the conversation; default `false`. Example: `true`. |
| `text` | string | no | — | Message text. Its role, and whether it is required, depend on the other fields in the call. Example: `Hello world`. |
| `thread_ts` | string | no | — | `ts` of the parent message, making this a reply. Use the parent's value, not a reply's. |
| `unfurl_links` | boolean | no | — | `true` enables unfurling of mainly text-based content. Example: `true`. |
| `unfurl_media` | boolean | no | — | `false` disables unfurling of media. Example: `false`. |
| `username` | string | no | — | Sets the bot's user name. Example: `My Bot`. |
| `unfurl_app_links` | boolean | no | — | `true` unfurls links from installed apps, `false` prevents it; if omitted, app links follow `unfurl_links`. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `agent_prompt_display_not_allowed` | Only the Slack client can set `client_context.agent_prompt_display`, when posting to the user's Slackbot DM. |
| `app_access_restricted` | The user isn't permitted to use this app. |
| `as_user_not_supported` | Workspace apps can't use the `as_user` parameter. |
| `attachment_payload_limit_exceeded` | The attachment payload is too large. |
| `cannot_reply_to_message` | Threaded replies aren't allowed on this message type. |
| `channel_not_found` | An invalid `channel` was passed. |
| `draft_already_deleted` | This draft was deleted previously. |
| `draft_already_sent` | This draft was sent previously. |
| `draft_has_conflict` | The client and server draft versions are out of sync. |
| `draft_not_found` | No such draft was found. |
| `duplicate_channel_not_found` | The channel tied to `client_msg_id` is invalid. |
| `duplicate_message_not_found` | No duplicate message is associated with `client_msg_id`. |
| `ekm_access_denied` | Sending to this channel has been disabled by admins, so the message was not delivered. |
| `invalid_blocks` | The message's blocks are invalid. |
| `invalid_blocks_format` | `blocks` is invalid JSON or does not follow Block Kit syntax. |
| `invalid_metadata_format` | Metadata was supplied in an invalid format. |
| `invalid_metadata_schema` | An invalid schema for metadata was supplied. |
| `is_archived` | The channel is archived. |
| `markdown_text_conflict` | Markdown text cannot be combined with `blocks` or `text`. |
| `message_limit_exceeded` | Too many messages are being sent on this team (details: https://slack.com/help/articles/115002422943-Usage-limits-for-free-workspaces). |
| `messages_tab_disabled` | The app's Messages tab is turned off. |
| `metadata_must_be_sent_from_app` | Only an app-level token may post or update message metadata. |
| `metadata_too_large` | Metadata size exceeds what is allowed. |
| `missing_file_data` | Sharing the file failed because required data was absent. |
| `msg_blocks_too_long` | The submitted blocks are too long. |
| `no_text` | Message text is missing. |
| `not_in_channel` | User messages cannot be posted to a channel the user is not in. |
| `posting_to_channel_denied` | Files and images cannot be posted to this channel, including `image_url`/`thumb_url` attachments and `image` blocks (e.g. GIFs); remove them and retry. |
| `rate_limited` | Too many messages were posted by the application; consult the rate limit docs. |
| `restricted_action` | A workspace preference blocks the authenticated user from posting. |
| `restricted_action_non_threadable_channel` | Thread replies cannot be posted in a `non_threadable` channel. |
| `restricted_action_read_only_channel` | No messages can be posted in a read-only channel. |
| `restricted_action_thread_locked` | Admins have locked the thread, so replies cannot be posted. |
| `restricted_action_thread_only_channel` | A thread-only channel does not accept top-level messages. |
| `send_on_behalf_not_allowed` | You cannot send on behalf of this user. |
| `slack_connect_canvas_sharing_blocked` | Canvas file sharing is turned off by an admin for all Slack Connect communications. |
| `slack_connect_file_link_sharing_blocked` | Slack File sharing is turned off by an admin for all Slack Connect communications. |
| `slack_connect_lists_sharing_blocked` | Lists sharing is turned off by an admin for all Slack Connect communications. |
| `team_not_found` | Happens with an org-wide token when `channel_name` is passed where `channel_id` is needed. |
| `too_many_attachments` | A message allows at most 100 attachments. |
| `too_many_contact_cards` | A message allows at most 10 contact cards. |

### Warnings

| Code | Meaning |
| --- | --- |
| `message_truncated` | A message `text` should not exceed 40,000 characters, and overly long messages get truncated. |

## Notes

- Keep `text` within 4,000 characters; longer text may be split into messages of about 4,000 each, listed in `split_message_timestamps`. Past 40,000 it is truncated with a `message_truncated` warning. With `blocks`, limits depend on the block type.
- With `blocks`, `text` is the notification fallback (recommended). Screen readers read top-level `text`, not block content: put everything needed there, or omit `text` so Slack builds it from supported blocks.
- About 1 message per second per channel, with generous bursts; a workspace-wide cap of several hundred per minute also applies. Posting to all public channels needs `chat:write.public`.
- A user ID as `channel` (`chat:write`) posts to App Home, opening the DM if needed. Private channels and MPIMs require the authed user to be a member. Bots cannot post in a two-user DM except via the app's shortcut or slash command; lacking permission gives `channel_not_found`. Usernames are deprecated.
- `username`, `icon_url`, `icon_emoji` require `chat:write.customize`; use them only with the user's permission and in response to something that user did. With them, a `U` ID posts in the `USLACK` DM (use a `D` ID for the app DM). Impersonated messages cannot be `chat.delete`d.
- URLs become hyperlinks by default (`parse` `none` removes them) and are unfurled; for Block Kit messages set `unfurl_links` and `unfurl_media` to false to stop previews. `mrkdwn` applies by default or with `parse` `none`; `full` ignores it. JSON POST bodies work.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
