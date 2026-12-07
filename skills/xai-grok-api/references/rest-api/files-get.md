---
source: https://docs.grok.com/developers/rest-api-reference/files/manage
---

# GET /v1/files/{file_id}

Retrieve metadata for a single file by ID. Errors with 404 if the file doesn't exist, has been deleted, or has passed its `expires_at`.

## Signature / Usage

```
GET /v1/files/{file_id}
```

Response example:

```json
{}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `file_id` | string | required | The file's `id` returned by upload or list. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `bytes` | integer | required | The size of the file, in bytes. |
| `created_at` | integer | required | The Unix timestamp (in seconds) for file creation time. |
| `expires_at` | integer \| null | — | The Unix timestamp (in seconds) for file expiry time. null if file does not expire. |
| `filename` | string | required | The name of the file. |
| `id` | string | required | The file identifier, which can be used in other API requests. |
| `object` | string | required | The object type, which is always `file`. Only included for compatability. |
| `public_url` | string \| null | — | Public URL for the file. Only present when the file has an active public URL. |
| `public_url_expires_at` | integer \| null | — | Unix timestamp (seconds) when the public URL expires. Only present when the public URL has an independent expiry. |
| `purpose` | string | required | The intended purpose of the uploaded file. Only included for OAI compatability. |

## Notes

- The official response example is an empty object (`{}`); the official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/files/manage (retrieved 2026-12-07)

## Related

- [files-list.md](./files-list.md)
- [files-update.md](./files-update.md)
- [files-delete.md](./files-delete.md)
- [files-content-get.md](./files-content-get.md)
