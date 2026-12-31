---
source: https://docs.slack.dev/reference/methods/chat.postEphemeral
---

# chat.postEphemeral

Posts an ephemeral message that only one chosen user in a channel or private conversation can see.

## Signature / Usage

```http
POST https://slack.com/api/chat.postEphemeral
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api chat.postEphemeral` |
| JavaScript (Bolt) | `app.client.chat.postEphemeral` |
| Python (Bolt) | `app.client.chat_postEphemeral` |
| Java (Bolt) | `app.client().chatPostEphemeral` |

Example success response:

```json
{
  "ok": true,
  "message_ts": "1502210682.580145"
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
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | Channel, private group or IM channel to post in, as an encoded ID or a name. |
| `user` | — | yes | — | ID of the user who receives the ephemeral message; they should be in `channel`. Example: `U0BPQUNTA`. |
| `as_user` | boolean | no | — | (Legacy) `true` posts as the authed user. Default is `true` when the `chat:write:bot` scope is not included, otherwise `false`. Example: `true`. |
| `attachments` | — | no | — | Structured attachments as a JSON array, sent URL-encoded. Example: `[{"pretext": "pre-hello", "text": "text-world"}]`. |
| `blocks` | — | no | — | Structured blocks as a JSON array, sent URL-encoded. Example: `[{"type": "section", "text": {"type": "plain_text", "text": "Hello world"}}]`. |
| `icon_emoji` | string | no | — | Emoji used as the message icon; takes precedence over `icon_url`. Example: `:chart_with_upwards_trend:`. |
| `icon_url` | string | no | — | URL of an image to use as the message icon. Example: `http://lorempixel.com/48/48`. |
| `link_names` | boolean | no | — | Finds channel names and usernames and turns them into links. Example: `true`. |
| `markdown_text` | string | no | — | Message text in markdown, up to 12,000 characters. Should not be combined with `blocks` or `text`. Example: `**This is bold text**`. |
| `metadata` | — | no | — | URL-encoded JSON with an `entities` array of work object entity metadata; each entity needs `entity_type`, `entity_payload`, `external_ref` and `url`. `event_type`/`event_payload` is ignored: ephemeral messages are not stored and never fire `message_metadata_*` events. Example: `{"entities": []}`. |
| `parse` | — | no | — | Controls how the message is treated; default `none`. Values: `none`, `full`, `mrkdwn`, `false`. Example: `full`. |
| `text` | — | no | — | Message text. Its role, and whether it is required, depend on the other fields in the call. Example: `Hello world`. |
| `thread_ts` | — | no | — | `ts` of the parent message to post in its thread (not a reply's `ts`). Ephemeral thread messages show only if the thread is already active. |
| `username` | string | no | — | Sets the bot's user name. Example: `My Bot`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_reply_to_message` | Threaded replies aren't allowed on this message type. |
| `channel_not_found` | An invalid `channel` was passed. |
| `invalid_attachments` | Attachments containing blocks are not allowed. |
| `invalid_blocks` | The message's blocks are invalid. |
| `invalid_blocks_format` | `blocks` is invalid JSON or does not follow Block Kit syntax. |
| `is_archived` | The channel is archived. |
| `markdown_text_conflict` | Markdown text cannot be combined with `blocks` or `text`. |
| `message_limit_exceeded` | The team's members are sending too many messages; see https://slack.com/help/articles/115002422943-Usage-limits-for-free-workspaces for limits. |
| `messages_tab_disabled` | The app's Messages tab is turned off. |
| `msg_too_long` | The message text exceeds the allowed length. |
| `no_text` | The message has no text. |
| `not_in_channel` | User messages cannot be posted to a channel the user is not in. |
| `restricted_action` | A workspace preference blocks the authenticated user from posting. |
| `restricted_action_read_only_channel` | No messages can be posted in a read-only channel. |
| `too_many_attachments` | A message allows at most 100 attachments. |
| `user_not_in_channel` | The intended recipient is not a member of that channel. |

## Notes

- Delivery is not guaranteed: the recipient needs to be active in Slack and in `channel`. A user outside the channel triggers `user_not_in_channel`. Messages do not persist across reloads, apps or sessions and cannot be recovered. Avoid unsolicited ones.
- The returned `message_ts` cannot be used with `chat.update`, since no real message is stored.
- With `blocks`, `text` is the notification fallback; otherwise it is the body. It is not enforced with `blocks` or `attachments` but is strongly advised. Keep it to a few thousand bytes; one message should not exceed 4,000 bytes.
- `user` must be a user ID, not a username or display name. Workspace apps that are not members of the channel get `no_permission`.
- Public channels take a name or ID; so do private groups, provided the authed user belongs to them. IMs: with `as_user` false the bot posts (IM ID, or a username such as `@chris` for that user's `USLACK` channel); with true, IM ID only, as the user.
- Classic apps: omitted `as_user` is inferred from scopes and token. `false` posts a `bot_message` as the app; `true` posts as the authed user (needs `client` or preferably `chat:write:user`).
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [chat methods](./README.md)
- [Scopes](../../scopes/README.md)
