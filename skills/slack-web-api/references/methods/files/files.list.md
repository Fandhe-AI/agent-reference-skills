---
source: https://docs.slack.dev/reference/methods/files.list
---

# files.list

Lists files for a team, channel or user, with optional filters.

## Signature / Usage

```http
GET https://slack.com/api/files.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.list` |
| JavaScript (Bolt) | `app.client.files.list` |
| Python (Bolt) | `app.client.files_list` |
| Java (Bolt) | `app.client().filesList` |

Example success response:

```json
{
  "ok": true,
  "files": [
    {
      "id": "F0S43P1CZ",
      "created": 1531763254,
      "timestamp": 1531763254,
      "name": "billair.gif",
      "title": "billair.gif",
      "mimetype": "image/gif",
      "filetype": "gif",
      "pretty_type": "GIF",
      "user": "U061F7AUR",
      "editable": false,
      "size": 144538,
      "mode": "hosted",
      "is_external": false,
      "external_type": "",
      "is_public": true,
      "public_url_shared": false,
      "display_as_bot": false,
      "username": "",
      "url_private": "https://.../billair.gif",
      "url_private_download": "https://.../billair.gif",
      "thumb_64": "https://.../billair_64.png",
      "thumb_80": "https://.../billair_80.png",
      "thumb_360": "https://.../billair_360.png",
      "thumb_360_w": 176,
      "thumb_360_h": 226,
      "thumb_160": "https://.../billair_=_160.png",
      "thumb_360_gif": "https://.../billair_360.gif",
      "image_exif_rotation": 1,
      "original_w": 176,
      "original_h": 226,
      "deanimate_gif": "https://.../billair_deanimate_gif.png",
      "pjpeg": "https://.../billair_pjpeg.jpg",
      "permalink": "https://.../billair.gif",
      "permalink_public": "https://.../...",
      "channels": [
        "C0T8SE4AU"
      ],
      "groups": [],
      "ims": [],
      "comments_count": 0
    },
    {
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
      "channels": [
        "C0T8SE4AU"
      ],
      "groups": [],
      "ims": [],
      "comments_count": 0
    }
  ],
  "paging": {
    "count": 100,
    "total": 2,
    "page": 1,
    "pages": 1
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | no | — | Channel ID; only files appearing in that channel are returned. |
| `count` | — | no | `100` | Count value used for paging. |
| `page` | — | no | `1` | Page number used for paging. |
| `show_files_hidden_by_limit` | boolean | no | — | Include truncated info for files hidden because they are too old and the owning team exceeds its file limit. Example: `true`. |
| `team_id` | string | no | — | Encoded ID of the team whose files to list. Required with an org token. |
| `ts_from` | string | no | — | Only files created after this timestamp, inclusive. Example: `123456789`. |
| `ts_to` | string | no | — | Only files created before this timestamp, inclusive. Example: `123456789`. |
| `types` | string | no | `all` | File type filter; several values can be comma-separated (`types=spaces,snippets`). Default `all` applies no filtering. Example: `images`. |
| `user` | string | no | — | Only files created by this one user. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `missing_argument` | A required argument was omitted. |
| `slack_connect_canvas_sharing_blocked` | An admin disabled sharing Canvas links across Slack Connect communications. |
| `unknown_type` | The `types` value is invalid. |
| `user_not_found` | The `user` argument is invalid. |

## Notes

- Returns file objects followed by paging information.
- `team_id` matters only with an org-level token and is ignored for workspace-level tokens.
- In Free workspaces, set `show_files_hidden_by_limit` to get the IDs of tombstoned files so they can be deleted or revoked; their content stays redacted.
- `types` values include (not an exhaustive list) `all`, `spaces` (posts), `snippets`, `images`, `gdocs`, `zips`, `pdfs`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
