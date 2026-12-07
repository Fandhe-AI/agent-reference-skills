---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# GET /v1/collections/{collection_id}/documents/{file_id}

Retrieve document metadata in a collection.

## Signature / Usage

```
GET /v1/collections/{collection_id}/documents/{file_id}
```

Response example:

```json
{
  "file_metadata": {
    "file_id": "file_94847856-a56f-4b1e-82dd-7fe0b3af43d9",
    "name": "tsla-20250630.txt",
    "size_bytes": "119237",
    "content_type": "text/plain",
    "created_at": "2025-09-16T19:06:53.472088Z",
    "expires_at": null,
    "hash": "a15b2225695f242af60e5d99a7455b0a2e371dac88283401ebc013dba1dfbc84"
  },
  "fields": {
    "type": "10-Q"
  },
  "status": "DOCUMENT_STATUS_PROCESSED",
  "error_message": ""
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | required | The ID of the collection this document belongs to. |
| `file_id` | string | required | The ID of the document to use for this request. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team the document belongs to. If not provided, the team ID will be derived from your request credentials. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `file_metadata` | object | — | Metadata of an uploaded file. |
| `file_metadata.file_id` | string | — | The document ID. |
| `file_metadata.name` | string | — | The name of the document. |
| `file_metadata.size_bytes` | string | — | The size of the document, in bytes. |
| `file_metadata.content_type` | string | — | MIME type. |
| `file_metadata.created_at` | string | — | The Unix timestamp for when the document was created. |
| `file_metadata.expires_at` | string | — | The Unix timestamp for when the document will expire. |
| `file_metadata.hash` | string | — | — |
| `file_metadata.upload_status` | string | — | — |
| `file_metadata.upload_error_message` | string | — | Error message if upload failed. |
| `file_metadata.processing_status` | string | — | Processing status of the file (pending, processing, complete, failed, skipped). |
| `file_metadata.file_path` | string | — | Optional: hierarchical path for the file (e.g., "folder1/subfolder"). This is relative to the team root and does not include the filename. |
| `fields` | object | — | — |
| `status` | "DOCUMENT_STATUS_UNKNOWN" \| "DOCUMENT_STATUS_PROCESSING" \| "DOCUMENT_STATUS_PROCESSED" \| "DOCUMENT_STATUS_FAILED" | — | — |
| `error_message` | string | — | Any error that occurred while processing. |
| `last_indexed_at` | string | — | Timestamp of when this document was last indexed. Empty if it hasn't been. |

## Notes

- Response Body: this is the document object, shared by the list and batch-get responses (as `documents[]`).
- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-documents-list.md](./collections-documents-list.md)
- [collections-documents-regenerate.md](./collections-documents-regenerate.md)
- [collections-documents-remove.md](./collections-documents-remove.md)
