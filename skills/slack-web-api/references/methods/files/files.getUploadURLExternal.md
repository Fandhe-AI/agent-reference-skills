---
source: https://docs.slack.dev/reference/methods/files.getUploadURLExternal
---

# files.getUploadURLExternal

Returns a URL and file ID for uploading a file to share in channels.

## Signature / Usage

```http
POST https://slack.com/api/files.getUploadURLExternal
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api files.getUploadURLExternal` |
| JavaScript (Bolt) | `app.client.files.getUploadURLExternal` |
| Python (Bolt) | `app.client.files_getUploadURLExternal` |
| Java (Bolt) | `app.client().filesGetUploadURLExternal` |

Example success response:

```json
{
  "ok": true,
  "upload_url": "https://files.slack.com/upload/v1/ABC123...",
  "file_id": "F123ABC456"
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
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `length` | integer | yes | — | File size in bytes; minimum `1`. Example: `53072`. |
| `filename` | string | yes | — | Name of the uploaded file. Example: `laughingoutloudcat.jpg`. |
| `snippet_type` | string | no | — | Syntax type of the snippet being uploaded. Example: `python`. |
| `alt_txt` | string | no | — | Image description for screen readers. Example: `Aerial view of the Bixby Bridge and coastline of the Big Sur area in California`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `alt_txt_too_large` | The image description exceeds the 1000-character limit. |
| `file_type_not_allowed` | This type of file is not allowed. |
| `file_upload_size_restricted` | The file is too large because the team restricts large uploads. |
| `file_uploads_disabled` | The team has turned off all file uploads. |
| `file_uploads_except_images_disabled` | Only image files can be uploaded, as other uploads are disabled. |
| `missing_argument` | A required argument is absent, typically only when `length` is 0. |
| `snippet_too_large` | The given `length` exceeds the 1MB snippet limit. |
| `storage_limit_reached` | The file storage limit is reached, which happens when free teams have uploaded 5GB of files. |
| `unknown_snippet_type` | `snippet_type` is not a supported value. |
| `unknown_subtype` | `subtype` is not a supported value. |
| `user_is_external_guest` | External guests are not allowed to upload or share files. |

## Notes

- Flow: call this method, POST the file to the returned URL (include the filename, e.g. `-F filename="@text.txt"`), then call `files.completeUploadExternal`.
- The body may be raw bytes or multipart form data. HTTP 200 means the upload succeeded; any other status is a failure.
- Files are processed asynchronously. No need to wait before completing: `files.completeUploadExternal` returns with no action until both processes finish. Without that call the upload is aborted and clients receive an error.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [files methods](./README.md)
- [Scopes](../../scopes/README.md)
