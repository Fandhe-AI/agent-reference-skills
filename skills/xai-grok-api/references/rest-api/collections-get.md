---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# GET /v1/collections/{collection_id}

Get a collection's metadata.

## Signature / Usage

```
GET /v1/collections/{collection_id}
```

Response example:

```json
{
  "collection_id": "collection_80100614-300c-4609-959b-a138fa90f542",
  "collection_name": "SEC Filings",
  "created_at": "2025-09-16T18:36:09.790629Z",
  "index_configuration": {
    "model_name": "grok-embedding-small"
  },
  "chunk_configuration": {
    "tokens_configuration": {
      "max_chunk_size_tokens": 1024,
      "chunk_overlap_tokens": 200,
      "encoding_name": "o200k_base"
    },
    "strip_whitespace": true,
    "inject_name_into_chunks": false
  },
  "documents_count": 0,
  "collection_description": "Filings from the SEC for financial analysis"
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | required | The ID of the collection to request. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team that owns the collection. If not provided, the team ID will be derived from your request credentials. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | Fields identical to the collection object in the Response Body of [collections-create.md](./collections-create.md). |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-list.md](./collections-list.md)
- [collections-update.md](./collections-update.md)
- [collections-delete.md](./collections-delete.md)
