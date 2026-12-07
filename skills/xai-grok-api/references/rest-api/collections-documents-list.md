---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# GET /v1/collections/{collection_id}/documents

List documents in a collection.

## Signature / Usage

```
GET /v1/collections/{collection_id}/documents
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
      "fields": {
        "type": "10-Q"
      },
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
| `collection_id` | string | required | The ID of the collection to list documents from. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team owning the documents. If not provided, the team ID will be derived from your request credentials. |
| `limit` | integer | — | A limit on the number of objects to be returned. Max 100 items per request. If not provided, set the default to 100 items. |
| `order` | "ORDERING_UNKNOWN" \| "ORDERING_ASCENDING" \| "ORDERING_DESCENDING" | — | The ordering to sort the returned documents. If not provided, the default order is Descending. |
| `sort_by` | "DOCUMENTS_SORT_BY_NAME" \| "DOCUMENTS_SORT_BY_SIZE" \| "DOCUMENTS_SORT_BY_AGE" | — | The parameter that the documents will be sorted by. If not provided, the default is to sort by `name`. |
| `pagination_token` | string | — | Optional token to retrieve the next page. Provided by `pagination_token` in a previous `ListDocumentsResponse`. |
| `name` | string | — | The name of the documents to get. DEPRECATED: Use filter field instead with "name:value" |
| `filter` | string | — | Filter expression to narrow down results. Supports filtering on file metadata (name, content_type, size_bytes, created_at) and document fields (status, fields.{key}) Examples: - 'status:DOCUMENT_STATUS_PROCESSED' - 'name:"quarterly" AND status:!DOCUMENT_STATUS_FAILED' - 'fields.isbn:"978-1-234567-89-0"' - 'size_bytes:>5000000 AND content_type:application/pdf' |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `documents` | array\<object> | — | List of documents. |
| `documents[].*` | — | — | Each element has the same fields as the Response Body of [collections-documents-get.md](./collections-documents-get.md) (`file_metadata`, `fields`, `status`, `error_message`, `last_indexed_at`). |
| `pagination_token` | string | — | Token to be sent in the next `ListDocumentsRequest`'s `pagination_token` for retrieving the next page. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-documents-get.md](./collections-documents-get.md)
- [collections-documents-batch-get.md](./collections-documents-batch-get.md)
