---
source: https://docs.slack.dev/reference/methods/files.upload
---

# files.upload

Deprecated: uploads an existing file or creates a new one.

## Signature / Usage

```http
POST https://slack.com/api/files.upload
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.upload` |
| JavaScript (Bolt) | `app.client.files.upload` |
| Python (Bolt) | `app.client.files_upload` |
| Java (Bolt) | `app.client().filesUpload` |

Example success response:

```json
{
  "ok": true,
  "file": {
    "id": "F0TD00400",
    "created": 1532293501,
    "timestamp": 1532293501,
    "name": "dramacat.gif",
    "title": "dramacat",
    "mimetype": "image/jpeg",
    "filetype": "gif",
    "pretty_type": "JPEG",
    "user": "U0L4B9NSU",
    "editable": false,
    "size": 43518,
    "mode": "hosted",
    "is_external": false,
    "external_type": "",
    "is_public": false,
    "public_url_shared": false,
    "display_as_bot": false,
    "username": "",
    "url_private": "https://.../dramacat.gif",
    "url_private_download": "https://.../dramacat.gif",
    "thumb_64": "https://.../dramacat_64.gif",
    "thumb_80": "https://.../dramacat_80.gif",
    "thumb_360": "https://.../dramacat_360.gif",
    "thumb_360_w": 360,
    "thumb_360_h": 250,
    "thumb_480": "https://.../dramacat_480.gif",
    "thumb_480_w": 480,
    "thumb_480_h": 334,
    "thumb_160": "https://.../dramacat_160.gif",
    "image_exif_rotation": 1,
    "original_w": 526,
    "original_h": 366,
    "permalink": "https://.../dramacat.gif",
    "permalink_public": "https://.../More-Path-Components",
    "comments_count": 0,
    "is_starred": false,
    "shares": {
      "private": {
        "D0L4B9P0Q": [
          {
            "reply_users": [],
            "reply_users_count": 0,
            "reply_count": 0,
            "ts": "1532293503.000001"
          }
        ]
      }
    },
    "channels": [],
    "groups": [],
    "ims": [
      "D0L4B9P0Q"
    ],
    "has_rich_preview": false
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `files:write` |
| User token scopes | `files:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channels` | string | no | — | Channels to share the file in, as comma-separated names or IDs. |
| `content` | string | no | — | File contents as a POST variable. Without it, `file` is required. Example: `...`. |
| `file` | — | no | — | File contents sent as `multipart/form-data`. Without it, `content` is required. Example: `...`. |
| `filename` | string | no | — | Name of the file. Example: `foo.txt`. |
| `filetype` | string | no | — | File type identifier. Example: `php`. |
| `initial_comment` | string | no | — | Message text that introduces the file in the given `channels`. Example: `Best!`. |
| `thread_ts` | string | no | — | `ts` of the message to reply to with this file. Use the thread parent's `ts`, never that of a reply. |
| `title` | string | no | — | Title for the file. Example: `My File`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `blocked_file_type` | An admin has disabled uploads of this file type. |
| `channel_not_found` | One or more `channels` values were invalid. |
| `invalid_channel` | At least one supplied channel is invalid. |
| `invalid_thread_ts` | The `thread_ts` value was invalid. |
| `malware_detected` | Upload blocked because the file may contain a virus or other malware. |
| `method_deprecated` | The API is deprecated; see `/changelog/2024-04-a-better-way-to-upload-files-is-here-to-stay`. |
| `not_in_channel` | The authenticated user is not a channel member. |
| `post_contents_too_large` | The file content exceeds 130kb. |
| `posting_to_general_channel_denied` | An admin has limited who can post in #general. |
| `slack_connect_blocked_file_type` | Uploading certain file types is blocked across Slack Connect communications. |
| `slack_connect_clip_sharing_blocked` | An admin disabled Clip sharing in Slack Connect channels. |
| `slack_connect_file_upload_sharing_blocked` | An admin disabled File uploads across Slack Connect communications. |

### Warnings

| Code | Meaning |
| --- | --- |
| `method_deprecated` | `files.upload` is deprecated; switch to the modern upload methods (see `/changelog/2024-04-a-better-way-to-upload-files-is-here-to-stay`). |

## Notes

- Do not use for new code. The method was deprecated in April 2024, with sunset set for November 12, 2025. Upload with `files.getUploadURLExternal`, then `files.completeUploadExternal`.
- Either `file` (`multipart/form-data`) or `content` (POST variable) is required. `content` suits turning a long paste into a file and forces editable mode; multipart uploads become hosted or editable based on detected type and size.
- Type is inferred from the filename and magic bytes for supported formats; a valid `filetype` overrides this. Snippet uploads are limited to 1 megabyte.
- `channels` shares on upload (comma-separated); the token owner must be a member of each. `thread_ts` (parent message `ts`) posts into a thread.
- With only `filename`, the `title` is that name minus its extension. Put the extension in `title` if it should show in Slack.
- New files are private to the owner and become public once shared into a public channel, including at upload time. Success returns a file object.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
