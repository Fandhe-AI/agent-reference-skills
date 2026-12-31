---
source: https://docs.slack.dev/reference/methods/files.remote.add
---

# files.remote.add

Registers a file from a remote service in Slack.

## Signature / Usage

```http
POST https://slack.com/api/files.remote.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.remote.add` |
| JavaScript (Bolt) | `app.client.files.remote.add` |
| Python (Bolt) | `app.client.files_remote_add` |
| Java (Bolt) | `app.client().filesRemoteAdd` |

Example success response:

```json
{
  "ok": true,
  "file": {
    "id": "F08EAQ813FW",
    "created": 1740062388,
    "timestamp": 1740062388,
    "name": "Test",
    "title": "Test",
    "mimetype": "application/vnd.slack-remote",
    "filetype": "remote",
    "pretty_type": "Remote",
    "user": "U123A4BCDE5",
    "user_team": "T123A4BC5DE",
    "editable": false,
    "size": 0,
    "mode": "external",
    "is_external": true,
    "external_type": "app",
    "is_public": false,
    "public_url_shared": false,
    "display_as_bot": false,
    "username": "",
    "url_private": "https://docs.google.com/document/d/123/edit?tab=t.0",
    "media_display_type": "unknown",
    "permalink": "https://thetestenv.slack.com/files/U123A4BCDE5/F08EAQ813FW/test",
    "comments_count": 0,
    "is_starred": false,
    "shares": {},
    "channels": [],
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
| `external_id` | string | yes | — | Unique GUID for the file, defined by its creator. Example: `123456`. |
| `external_url` | string | yes | — | URL where the remote file lives. Example: `http://example.com/my_cloud_service_file/abc123`. |
| `title` | string | yes | — | Title of the shared file. Example: `Danger, High Voltage!`. |
| `filetype` | string | no | — | Type of the file. Example: `doc`. |
| `indexable_file_contents` | — | no | — | Text file (txt, pdf, doc, etc.) of search terms that helps people discover the remote file. Example: `...`. |
| `preview_image` | — | no | — | Document preview image, sent as `multipart/form-data`. Example: `...`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_image` | The image couldn't be processed; try a JPG or PNG. |
| `bad_title` | The title is too long. |
| `bot_user_required` | A bot user token is required. |
| `invalid_external_id` | `external_id` exceeds 255 characters or contains non-ASCII characters. |
| `too_large` | The uploaded image's dimensions are too large. |

## Notes

- Adding does not share: call `files.remote.share` to make the file visible. This is an upsert, so re-adding an existing file updates it.
- Remote files are workspace-wide (org-wide on Enterprise), so a bot must add them, not an individual user. Previews must be at least `800w x 400h`.
- Corrected from the official docs: the usage text asks for the legacy `bot` scope; the method's scope listing gives `remote_files:write`.
- `external_id` is the external host's unique ID for the file. `preview_image` is a binary image shown when the file is shared.
- `indexable_file_contents` is a text file that search matches against, like HTML `alt` text: a description, keywords or other text standing in for the file.
- `has_rich_preview` may be `false` at first despite a `preview_image`, since parsing takes a few seconds; a later call with the same `external_id` shows `"has_preview_image": true`.
- `url_private` in the response is your `external_url` and can point to any host, so never send Slack tokens or cookies to it.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
