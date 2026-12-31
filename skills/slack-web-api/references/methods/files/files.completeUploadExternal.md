---
source: https://docs.slack.dev/reference/methods/files.completeUploadExternal
---

# files.completeUploadExternal

Finalizes a file upload started with `files.getUploadURLExternal`.

## Signature / Usage

```http
POST https://slack.com/api/files.completeUploadExternal
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.completeUploadExternal` |
| JavaScript (Bolt) | `app.client.files.completeUploadExternal` |
| Python (Bolt) | `app.client.files_completeUploadExternal` |
| Java (Bolt) | `app.client().filesCompleteUploadExternal` |

Example success response:

```json
{
  "ok": true,
  "files": [
    {
      "id": "F123ABC456",
      "title": "slack-test"
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `files:write` |
| User token scopes | `files:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `files` | array | yes | — | Array of file IDs, each with an optional title. Example: `[{"id":"F044GKUHN9Z", "title":"slack-test", "highlight_type":"png"}]`. |
| `channel_id` | — | no | — | Channel to share the file in; if omitted the file is private. Example: `C0NF841BK`. |
| `thread_ts` | string | no | — | `ts` of the parent message to post the file as a reply; never use a reply's `ts`. Provide only one channel with it. Example: `1524523204.000192`. |
| `channels` | string | no | — | Comma-separated channel or user IDs to share the file with. Example: `C0NF841BK,C2AW648GH`. |
| `initial_comment` | string | no | — | Message text that introduces the file in the given channels. |
| `blocks` | string | no | — | URL-encoded JSON array of rich text blocks; ignored when `initial_comment` is provided. Example: `[{"type": "section", "text": {"type": "plain_text", "text": "Hello world"}}]`. |
| `username` | — | no | — | Bot user name shown on the file share message. Requires `chat:write.customize`. Example: `My Bot`. |
| `icon_url` | string | no | — | Image URL used as the icon of the file share message. Requires `chat:write.customize`. Example: `http://lorempixel.com/48/48`. |
| `icon_emoji` | string | no | — | Emoji used as the message icon, overriding `icon_url`. Requires `chat:write.customize`. Example: `:chart_with_upwards_trend:`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | The user doesn't own the file. |
| `blocked_file_type` | An admin has disabled uploads of this file type. |
| `channel_not_found` | An invalid `channel_id` was passed. |
| `channels_limit_exceeded` | Too many channels; each request allows at most 100. |
| `file_not_found` | No file was found for the upload ticket. |
| `file_type_not_allowed` | The team's `allowed_file_upload_types` preference does not permit this file type. |
| `file_update_failed` | Updating the file failed. |
| `file_upload_quota_exceeded` | The user's monthly file upload quota is used up. |
| `file_uploads_except_images_disabled` | This team permits image uploads only. |
| `invalid_blocks` | The blocks are wrongly formatted. |
| `invalid_channel` | The channel was not found or is invalid. |
| `msg_too_long` | The initial comment or blocks are too large to be stored with the file. |
| `not_in_channel` | The user or bot must be a member of the given channel. |
| `posting_to_channel_denied` | The user is not authorized to post in the channel. |
| `slack_connect_blocked_file_type` | Certain file extensions cannot be uploaded in any Slack Connect communications. |
| `slack_connect_clip_sharing_blocked` | An admin disabled Clip sharing in Slack Connect channels. |
| `slack_connect_file_upload_sharing_blocked` | An admin disabled File uploads across Slack Connect communications. |
| `user_is_external_guest` | External guests are not allowed to upload or share files. |

## Notes

- Call after uploading to the returned URL, to share the file in Slack. Without a `channel_id` the file stays private.
- If never called, the uploaded file and its metadata are discarded.
- Can be called only once.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
