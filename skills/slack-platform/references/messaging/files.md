---
source: https://docs.slack.dev/messaging/working-with-files
---

# Uploading and downloading files

Upload to Slack in three steps (get URL, POST bytes, complete) and download with a bearer token.

## Signature / Usage

```sh
curl --location 'https://slack.com/api/files.getUploadURLExternal' \
--header 'Authorization: Bearer {token}' \
--form 'filename="hello.txt"' \
--form 'length="12"'
```

```sh
curl --location 'https://slack.com/api/files.completeUploadExternal' \
--header 'Authorization: Bearer {token}' \
--form 'files="[{\"title\":\"Hello file\", \"id\":\"F012AB3CDE4\"}]"' \
--form 'channel_id="C0123AB4CDE"' \
--form 'initial_comment="Hello file"'
```

Between them, POST the file bytes to the returned `upload_url` and check the HTTP status. Node, Python and Java SDKs wrap all three in `uploadV2` helpers.

## Options / Props

| Step | Parameter | Description |
| --- | --- | --- |
| Get URL | `filename`, `length` | Required; length in bytes; response has `upload_url`, `file_id` |
| Complete | `files` | Required; file IDs with optional titles |
| Complete | `channel_id` | Share target; omit to keep the file private |
| Complete | `channels` | Comma-separated channel IDs |
| Complete | `initial_comment` | Introductory message text |

| Method | Purpose |
| --- | --- |
| `files.info`, `files.list` | Read file data (`files:read`) |
| `files.delete` | Delete a file |
| `files.sharedPublicURL` / `files.revokePublicURL` | Enable / disable public sharing |

Events: `file_created`, `file_shared`, `file_unshared`, `file_change`, `file_public`, `file_deleted`.

## Notes

- Scopes: `files:read` to read and download, `files:write` to upload.
- Slack scans uploads for malware before they become available, so large files take longer.
- Download with `GET` on `url_private` or `url_private_download` and `Authorization: Bearer`.
- Security: a [remote file](./remote-files.md)'s `url_private` is an app-chosen external URL (`mode: "external"`, `is_external: true`, `filetype: "remote"`). Never send Slack credentials to it.
- Before attaching credentials to `url_private`, `url_private_download` or thumbnails: require `https`, match the parsed host exactly (e.g. `files.slack.com`), and check every redirect, dropping `Authorization` and cookies on failures.
- Source inconsistency: the upload-bytes sample passes a `postman-cloud://` path to `--data-binary`, and `files:write` is described as also removing remote files.

## Related

- [Remote files](./remote-files.md)
