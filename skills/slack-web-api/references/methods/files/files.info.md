---
source: https://docs.slack.dev/reference/methods/files.info
---

# files.info

Returns details about a single file.

## Signature / Usage

```http
GET https://slack.com/api/files.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.info` |
| JavaScript (Bolt) | `app.client.files.info` |
| Python (Bolt) | `app.client.files_info` |
| Java (Bolt) | `app.client().filesInfo` |

Example success response:

```json
{
  "ok": true,
  "file": {
    "id": "F0S43PZDF",
    "created": 1531763342,
    "timestamp": 1531763342,
    "name": "tedair.gif",
    "title": "tedair.gif",
    "mimetype": "image/gif",
    "filetype": "gif",
    "pretty_type": "GIF",
    "user": "U061F7AUR",
    "editable": false,
    "size": 137531,
    "mode": "hosted",
    "is_external": false,
    "external_type": "",
    "is_public": true,
    "public_url_shared": false,
    "display_as_bot": false,
    "username": "",
    "url_private": "https://.../tedair.gif",
    "url_private_download": "https://.../tedair.gif",
    "thumb_64": "https://.../tedair_64.png",
    "thumb_80": "https://.../tedair_80.png",
    "thumb_360": "https://.../tedair_360.png",
    "thumb_360_w": 176,
    "thumb_360_h": 226,
    "thumb_160": "https://.../tedair_=_160.png",
    "thumb_360_gif": "https://.../tedair_360.gif",
    "image_exif_rotation": 1,
    "original_w": 176,
    "original_h": 226,
    "deanimate_gif": "https://.../tedair_deanimate_gif.png",
    "pjpeg": "https://.../tedair_pjpeg.jpg",
    "permalink": "https://.../tedair.gif",
    "permalink_public": "https://.../...",
    "comments_count": 0,
    "is_starred": false,
    "shares": {
      "public": {
        "C0T8SE4AU": [
          {
            "reply_users": [
              "U061F7AUR"
            ],
            "reply_users_count": 1,
            "reply_count": 1,
            "ts": "1531763348.000001",
            "thread_ts": "1531763273.000015",
            "latest_reply": "1531763348.000001",
            "channel_name": "file-under",
            "team_id": "T061EG9R6"
          }
        ]
      }
    },
    "channels": [
      "C0T8SE4AU"
    ],
    "groups": [],
    "ims": [],
    "has_rich_preview": false,
    "alt_txt": "tedair.gif"
  },
  "comments": [],
  "response_metadata": {
    "next_cursor": "dGVhbTpDMUg5UkVTR0w="
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `files:read` |
| User token scopes | `files:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `file` | string | yes | — | ID of the file to look up. Example: `F2147483862`. |
| `count` | integer | no | `100` | Count value used for paging. |
| `cursor` | string | no | — | Pagination cursor for one file's comments; pass the previous `response_metadata.next_cursor`. Optional to send, but paging is mandatory: without it you only get the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | — | Maximum items to return. A response can hold fewer even when more remain. Example: `20`. |
| `page` | integer | no | `1` | Page number used for paging. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | The file can't be accessed (slack connect). |
| `canvas_disabled_file_team` | The file's team has Canvas disabled. |
| `canvas_disabled_user_team` | For connected Channels, the user's team has Canvas disabled. |
| `canvas_globally_disabled` | This team has Canvas disabled. |
| `file_deleted` | The requested file is deleted. |
| `file_not_found` | The `file` value is invalid. |
| `not_visible` | You are not permitted to view the file. |
| `slack_connect_canvas_sharing_blocked` | An admin disabled sharing Canvas links across Slack Connect communications. |
| `template_not_visible` | You lack permission to view the template. |

## Notes

- The result holds a file object plus its comments (oldest first) and paging data: `count`, `total`, `page`, `pages`. `count` tops out at `1000` and `page` at `100`.
- Comments support cursor pagination: keep `limit` below `1000` (`200` or fewer is recommended), then send `response_metadata.next_cursor` back as `cursor`.
- Bot user tokens can read files that appear in channels the bot belongs to.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
