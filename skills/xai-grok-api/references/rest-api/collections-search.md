---
source: https://docs.grok.com/developers/rest-api-reference/collections/search
---

# POST /v1/documents/search

Search for content related to the query within the given collections.

## Signature / Usage

```
POST /v1/documents/search
```

Request example:

```json
{
  "query": "What is the revenue in the last quarter?",
  "source": {
    "collection_ids": [
      "collection_80100614-300c-4609-959b-a138fa90f542"
    ]
  },
  "filter": "document_type = \"financial_report\" AND year > 2020"
}
```

Response example:

```json
{
  "matches": [
    {
      "file_id": "file_ac3c5728-7399-41fc-bd62-0fef0042de9c",
      "chunk_id": "0199717c-511b-7a80-bab3-dfe9a27f82ab",
      "chunk_content": ", deferred revenue related to such customer payments amounted to $2.10 billion and $1.77 billion, respectively, mainly due to contractual payment terms. Revenue recognized from the deferred revenue balances as of December 31, 2024 and 2023 was $944 million and $873 million for the six months ended June 30, 2025 and 2024, respectively. We have elected the practical expedient to omit disclosure of the amount of the transaction price allocated to remaining performance obligations for contracts with an original expected contract length of one year or less. As of June 30, 2025, total transaction price allocated to performance obligations that were unsatisfied or partially unsatisfied for contracts with an original expected length of more than one year was $10.38 billion. Of this amount, we expect to recognize $5.47 billion in the next 12 months and the rest over the remaining performance obligation period. Changes in government and economic incentives or tariffs may impact the transaction price or our ability to e",
      "score": 1.1447691,
      "collection_ids": [
        "collection_80100614-300c-4609-959b-a138fa90f542"
      ]
    }
  ]
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `filter` | string \| null | — | Optional metadata filter string to apply to search results. Uses AIP-160 filter syntax for querying document metadata. Supports comparison operators: `=`, `!=`, `>`, `>=`, `<`, `<=` Supports logical operators: `AND`, `OR` Supports range syntax: `field:10..20` (inclusive) Examples: `author = "John"` or `year > 2020 AND category = "finance"` |
| `group_by` | object | — | — |
| `group_by.aggregate` | object \| object | — | — |
| `group_by.keys` | array\<string> | required | Metadata key(s) to group results by (e.g. "category", "department"). At least one key is required. |
| `instructions` | string \| null | — | User-defined instructions to be included in the search query. Defaults to generic search instructions. |
| `limit` | integer \| null | — | The number of chunks to return. Will always return the top matching chunks. Optional, defaults to 10. |
| `query` | string | required | The query to search for which will be embedded using the same embedding model as the one used for the source to query. |
| `ranking_metric` | "RANKING_METRIC_UNKNOWN" \| "RANKING_METRIC_L2_DISTANCE" \| "RANKING_METRIC_COSINE_SIMILARITY" | — | — |
| `retrieval_mode` | object \| object \| object | — | — |
| `source` | object | required | DocumentsSource defines the source of documents to search over. |
| `source.collection_ids` | array\<string> | required | The collection IDs to search in. |
| `source.rag_pipeline` | "chroma_db" \| "es" | — | — |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `matches` | array\<object> | required | The search matches. |
| `matches[].chunk_content` | string | required | The chunk content. |
| `matches[].chunk_id` | string | required | The chunk ID. |
| `matches[].collection_ids` | array\<string> | required | The collection ID(s). |
| `matches[].fields` | object | required | Metadata fields belonging to the document of this chunk. |
| `matches[].file_id` | string | required | The document ID. |
| `matches[].page_number` | integer | — | The dominant page number this chunk belongs to (0 for single-page docs). |
| `matches[].score` | number | required | The relevance score. |

## Notes

- Search uses the inference base URL `https://api.x.ai` and a Grok API key (`Authorization: Bearer <your xAI API key>`); collection management uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/search (retrieved 2026-12-07)

## Related

- [collections-overview.md](./collections-overview.md)
- [collections-create.md](./collections-create.md)
- [collections-documents-list.md](./collections-documents-list.md)
