---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# GET /v1/collections

List all the collections a team has.

## Signature / Usage

```
GET /v1/collections
```

Response example:

```json
{
  "collections": [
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
      "collection_type": "text",
      "collection_description": "Filings from the SEC for financial analysis"
    }
  ]
}
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team that owns the collections being listed. If not provided, the team ID will be derived from your request credentials. |
| `limit` | integer | — | A limit on the number of objects to be returned. Max 100 items per request. If not provided, set the default to 100 items. |
| `order` | "ORDERING_UNKNOWN" \| "ORDERING_ASCENDING" \| "ORDERING_DESCENDING" | — | The ordering to sort the returned collections. If not provided, the default order is Descending. |
| `sort_by` | "COLLECTIONS_SORT_BY_NAME" \| "COLLECTIONS_SORT_BY_AGE" | — | The parameter that the collections will be sorted by. If not provided, the default is to sort by `collection_name`. |
| `pagination_token` | string | — | Optional token to retrieve the next page. Provided by `pagination_token` in a previous `ListCollectionsResponse`. |
| `filter` | string | — | Filter expression to narrow down results. Supports filtering on: collection_id, collection_name (partial string matching), created_at, documents_count Examples: - 'collection_id = "collection_123"' - 'collection_name:"SEC" AND documents_count:>10' - 'collection_name = "report"' (partial match) - 'created_at:>2025-01-01T00:00:00Z' |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collections` | array\<object> | — | List of collections. |
| `collections[].*` | — | — | Each element has the same fields as the collection object in the Response Body of [collections-create.md](./collections-create.md) (`collection_id`, `collection_name`, `created_at`, `index_configuration`, `chunk_configuration`, `documents_count`, `field_definitions`, `collection_description`). |
| `pagination_token` | string | — | Token to be sent in the next `ListCollectionsRequest`'s `pagination_token` for retrieving the next page. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-create.md](./collections-create.md)
- [collections-get.md](./collections-get.md)
