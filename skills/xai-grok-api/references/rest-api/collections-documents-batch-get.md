---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# GET /v1/collections/{collection_id}/documents:batchGet

Get documents metadata in a batch request.

## Signature / Usage

```
GET /v1/collections/{collection_id}/documents:batchGet
```

Response example:

```json
{
  "documents": [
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
      "fields": {},
      "status": "DOCUMENT_STATUS_PROCESSED",
      "error_message": ""
    }
  ]
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | required | The ID of the collection that includes the documents. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team that owns the document. If `None`, the team ID will be derived from your request credentials. |
| `file_ids` | array\<string> | required | The IDs of the files to retrieve the document metadata from. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `documents` | array\<object> | — | Documents' metadata requested. |
| `documents[].*` | — | — | Each element has the same fields as the Response Body of [collections-documents-get.md](./collections-documents-get.md) (`file_metadata`, `fields`, `status`, `error_message`, `last_indexed_at`). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-documents-list.md](./collections-documents-list.md)
- [collections-documents-get.md](./collections-documents-get.md)
