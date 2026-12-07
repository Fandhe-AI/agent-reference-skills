---
source: https://docs.grok.com/developers/rest-api-reference/files/manage
---

# GET /v1/files

List files owned by the authenticated team, paginated. The response always returns a `pagination_token`; pass it back as a query parameter to fetch the next page. The end of the list is reached when the returned `data` array is shorter than `limit`.

## Signature / Usage

```
GET /v1/files
```

Response example:

```json
{
  "data": [
    {
      "id": "file_a128090d-f0c9-4873-bd84-e499777e7417",
      "object": "file",
      "bytes": 12345,
      "created_at": 1762345678,
      "expires_at": null,
      "filename": "document.pdf",
      "purpose": ""
    }
  ],
  "pagination_token": "file_a128090d-f0c9-4873-bd84-e499777e7417"
}
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | — | The maximum number of objects to be returned in a single response. |
| `order` | string | — | The ordering to sort the returned files. Use `asc` for ascending and `desc` for descending order. |
| `sort_by` | string | — | The field to sort by. Valid options: `created_at`, `filename`, `size`. Defaults to `created_at`. |
| `pagination_token` | string | — | The pagination token returned by the previous list files request. |
| `after` | string | — | Only included for compatibility. Use `pagination_token` instead. |
| `filter` | string | — | AIP-160 filter expression to narrow down results. See "Filter" below. |

### Filter

| Field | Type | Description |
|-------|------|-------------|
| `name` (or `file_name`) | string | Fuzzy match on filename |
| `file_id` | string | Exact match on file ID |
| `size_bytes` | integer | File size in bytes |
| `content_type` | string | Partial match on MIME type (e.g. `"pdf"` matches `"application/pdf"`) |
| `created_at` | timestamp | RFC 3339 timestamp (e.g. `"2024-01-01T00:00:00Z"`) |
| `expires_at` | timestamp | RFC 3339 timestamp |
| `upload_status` | string | Upload status (`"Complete"`) |
| `user_defined_id` | string | Exact match on user-defined ID |

| Expression | Kind | Description |
| --- | --- | --- |
| `=`, `!=`, `>`, `>=`, `<`, `<=` | Operators | — |
| `AND`, `OR`, `NOT` | Logical | — |
| `name:"quarterly report"` | Example | Fuzzy match on filename |
| `content_type = "pdf"` | Example | Files with PDF content type |
| `size_bytes > 1000000 AND created_at > "2024-01-01T00:00:00Z"` | Example | Files larger than 1 MB created after Jan 1, 2024 |
| `file_id = "file_abc123"` | Example | Exact file ID match |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `data` | array\<object> | required | List of files. |
| `data[].bytes` | integer | required | The size of the file, in bytes. |
| `data[].created_at` | integer | required | The Unix timestamp (in seconds) for file creation time. |
| `data[].expires_at` | integer \| null | — | The Unix timestamp (in seconds) for file expiry time. null if file does not expire. |
| `data[].filename` | string | required | The name of the file. |
| `data[].id` | string | required | The file identifier, which can be used in other API requests. |
| `data[].object` | string | required | The object type, which is always `file`. Only included for compatability. |
| `data[].public_url` | string \| null | — | Public URL for the file. Only present when the file has an active public URL. |
| `data[].public_url_expires_at` | integer \| null | — | Unix timestamp (seconds) when the public URL expires. Only present when the public URL has an independent expiry. |
| `data[].purpose` | string | required | The intended purpose of the uploaded file. Only included for OAI compatability. |
| `pagination_token` | string \| null | — | Pagination token to use with next request. |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/files/manage (retrieved 2026-12-07)

## Related

- [files-get.md](./files-get.md)
- [files-upload.md](./files-upload.md)
