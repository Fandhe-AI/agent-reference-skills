---
source: https://docs.slack.dev/reference/methods/files.remote.update
---

# files.remote.update

Updates a remote file that already exists.

## Signature / Usage

```http
POST https://slack.com/api/files.remote.update
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.remote.update` |
| JavaScript (Bolt) | `app.client.files.remote.update` |
| Python (Bolt) | `app.client.files_remote_update` |
| Java (Bolt) | `app.client().filesRemoteUpdate` |

Example success response:

```json
{
  "ok": true,
  "file": {
    "id": "F0123ABC456",
    "created": 1740066121,
    "timestamp": 1740066121,
    "name": "Test",
    "title": "Test",
    "mimetype": "application/msword",
    "filetype": "doc",
    "pretty_type": "Word Document",
    "user": "U123A4BCDE5",
    "user_team": "T123A4BC5DE",
    "editable": false,
    "size": 0,
    "mode": "external",
    "is_external": true,
    "external_type": "app",
    "is_public": true,
    "public_url_shared": false,
    "display_as_bot": false,
    "username": "",
    "url_private": "https://docs.google.com/document/d/123/edit?tab=t.0",
    "media_display_type": "unknown",
    "permalink": "https://thetestenv.slack.com/files/U123A4BCDE5/F0123ABC456/test",
    "comments_count": 0,
    "is_starred": false,
    "shares": {
      "public": {
        "C03QJUTKS4C": [
          {
            "reply_users": [],
            "reply_users_count": 0,
            "reply_count": 0,
            "ts": "1740066131.886799",
            "channel_name": "the-test-channel",
            "team_id": "T123A4BC5DE",
            "share_user_id": "U123A4BCDE5",
            "source": "UNKNOWN"
          }
        ],
        "C04567YFDK6": [
          {
            "reply_users": [],
            "reply_users_count": 0,
            "reply_count": 0,
            "ts": "1740066131.650279",
            "channel_name": "dev-test",
            "team_id": "T123A4BC5DE",
            "share_user_id": "U123A4BCDE5",
            "source": "UNKNOWN"
          }
        ]
      }
    },
    "channels": [
      "C12ABCDEF3G",
      "C12345ABCD6"
    ],
    "groups": [],
    "ims": [],
    "has_more_shares": false,
    "external_id": "1234",
    "external_url": "https://docs.google.com/document/d/123/edit?tab=t.0",
    "has_rich_preview": false,
    "file_access": "visible"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `remote_files:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `external_id` | string | no | — | Unique GUID for the file, defined by its creator. Example: `123456`. |
| `external_url` | string | no | — | URL where the remote file lives. Example: `http://example.com/my_cloud_service_file/abc123`. |
| `file` | string | no | — | ID of the file to look up. Example: `F2147483862`. |
| `filetype` | string | no | — | Type of the file. Example: `doc`. |
| `indexable_file_contents` | — | no | — | File whose contents help make the remote file searchable. Example: `...`. |
| `preview_image` | — | no | — | Document preview image, sent as `multipart/form-data`. Example: `...`. |
| `title` | string | no | — | Title of the shared file. Example: `Danger, High Voltage!`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_image` | The image couldn't be processed; try a JPG or PNG. |
| `bot_user_required` | A bot user token is required. |
| `failed_to_unshare` | The file was not found or is already unshared. |
| `file_not_found` | The file to be updated was not found. |
| `invalid_title` | The title provided is invalid. |
| `invalid_type` | The type provided is invalid. |
| `invalid_url` | The URL provided is invalid. |
| `too_large` | The uploaded image's dimensions are too large. |

## Notes

- `external_id` and the Slack file ID are immutable. To change them, remove the file and add it again.
- The returned `url_private` holds the `external_url` and may point anywhere, so never attach Slack tokens or cookies when requesting it.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
