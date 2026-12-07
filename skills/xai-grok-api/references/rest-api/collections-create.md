---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# POST /v1/collections

Create a collection.

## Signature / Usage

```
POST /v1/collections
```

Request example:

```json
{
  "collection_name": "SEC Filings",
  "index_configuration": {
    "model_name": "grok-embedding-small"
  },
  "chunk_configuration": {
    "tokens_configuration": {
      "max_chunk_size_tokens": 1024,
      "chunk_overlap_tokens": 200,
      "encoding_name": "o200k_base"
    },
    "strip_whitespace": true
  },
  "collection_description": "Filings from the SEC for financial analysis"
}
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

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team that will own this new collection. If not provided, the team ID will be derived from your request credentials. |
| `collection_name` | string | required | Name to use for the new collection. |
| `index_configuration` | object | — | — |
| `index_configuration.model_name` | string | — | Embedding model that would make the conversion. |
| `chunk_configuration` | object | — | — |
| `chunk_configuration.chars_configuration` | object | — | — |
| `chunk_configuration.chars_configuration.max_chunk_size_chars` | integer | — | Max length per chunk. |
| `chunk_configuration.chars_configuration.chunk_overlap_chars` | integer | — | Overlap between chunks, both sides. |
| `chunk_configuration.tokens_configuration` | object | — | — |
| `chunk_configuration.tokens_configuration.max_chunk_size_tokens` | integer | — | Max length per chunk. |
| `chunk_configuration.tokens_configuration.chunk_overlap_tokens` | integer | — | Overlap between chunks, both sides. |
| `chunk_configuration.tokens_configuration.encoding_name` | string | — | Name of the encoding to use for the tokenizer. |
| `chunk_configuration.ast_configuration` | object | — | Deprecated: Use CodeTokensConfiguration or CodeCharsConfiguration instead. |
| `chunk_configuration.ast_configuration.max_chunk_size_tokens` | integer | — | Max length per chunk. |
| `chunk_configuration.ast_configuration.encoding_name` | string | — | Name of the encoding to use for the tokenizer. |
| `chunk_configuration.table_configuration` | object | — | — |
| `chunk_configuration.table_configuration.max_chunk_size_tokens` | integer | — | Max length per chunk. |
| `chunk_configuration.table_configuration.encoding_name` | string | — | Name of the encoding to use for the tokenizer. |
| `chunk_configuration.markdown_tokens_configuration` | object | — | — |
| `chunk_configuration.markdown_tokens_configuration.max_chunk_size_tokens` | integer | — | Max length per chunk. |
| `chunk_configuration.markdown_tokens_configuration.chunk_overlap_tokens` | integer | — | Overlap between chunks, both sides. |
| `chunk_configuration.markdown_tokens_configuration.encoding_name` | string | — | Name of the encoding to use for the tokenizer. |
| `chunk_configuration.markdown_chars_configuration` | object | — | — |
| `chunk_configuration.markdown_chars_configuration.max_chunk_size_chars` | integer | — | Max length per chunk. |
| `chunk_configuration.markdown_chars_configuration.chunk_overlap_chars` | integer | — | Overlap between chunks, both sides. |
| `chunk_configuration.code_tokens_configuration` | object | — | — |
| `chunk_configuration.code_tokens_configuration.max_chunk_size_tokens` | integer | — | Max length per chunk. |
| `chunk_configuration.code_tokens_configuration.chunk_overlap_tokens` | integer | — | Overlap between chunks, both sides. |
| `chunk_configuration.code_tokens_configuration.encoding_name` | string | — | Name of the encoding to use for the tokenizer. |
| `chunk_configuration.code_chars_configuration` | object | — | — |
| `chunk_configuration.code_chars_configuration.max_chunk_size_chars` | integer | — | Max length per chunk. |
| `chunk_configuration.code_chars_configuration.chunk_overlap_chars` | integer | — | Overlap between chunks, both sides. |
| `chunk_configuration.bytes_configuration` | object | — | — |
| `chunk_configuration.bytes_configuration.max_chunk_size_bytes` | integer | — | Max length per chunk in bytes. |
| `chunk_configuration.bytes_configuration.chunk_overlap_bytes` | integer | — | Overlap between chunks in bytes. |
| `chunk_configuration.strip_whitespace` | boolean | — | Remove leading/trailing whitespce. |
| `chunk_configuration.inject_name_into_chunks` | boolean | — | Inject name into produced chunks. |
| `metric_space` | "HNSW_METRIC_UNKNOWN" \| "HNSW_METRIC_COSINE" \| "HNSW_METRIC_EUCLIDEAN" \| "HNSW_METRIC_INNER_PRODUCT" | — | Distance space for the HNSW index. |
| `version` | integer | — | Internal only. Version number of the Collection API used under the hood. This is an internal only setting so it is okay to be left ambiguous (no enum). |
| `field_definitions` | array\<object> | — | — |
| `field_definitions[].key` | string | required | The key/name of the field (e.g., "title", "author", "isbn"). |
| `field_definitions[].required` | boolean | — | If true, this field must be provided for every document added to the collection. Documents missing required fields will be rejected at upload time. |
| `field_definitions[].inject_into_chunk` | boolean | — | If true, this field's value will be injected at the start of each chunk generated from documents (for contextual retrieval). Improves retrieval accuracy by providing context about the document. |
| `field_definitions[].unique` | boolean | — | If true, this field's value must be unique across all documents within this collection. Duplicate values will be rejected. |
| `field_definitions[].description` | string | — | Optional description of what this field represents. |
| `collection_description` | string | — | Human-friendly description displayed to users and agents. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | — | UUIDv4 that represents an ID of the collection. |
| `collection_name` | string | — | Name of the collection. |
| `created_at` | string | — | The Unix timestamp for when the document was created. |
| `index_configuration` | object | — | — |
| `index_configuration.model_name` | string | — | Embedding model that would make the conversion. |
| `chunk_configuration` | object | — | Same fields and descriptions as `chunk_configuration` in the Request Body above (`chars_configuration`, `tokens_configuration`, `ast_configuration`, `table_configuration`, `markdown_tokens_configuration`, `markdown_chars_configuration`, `code_tokens_configuration`, `code_chars_configuration`, `bytes_configuration`, `strip_whitespace`, `inject_name_into_chunks`). |
| `documents_count` | integer | — | How many files the collection contains. |
| `field_definitions` | array\<object> | — | Field definitions for documents in this collection. Defines what fields documents can have and their constraints. |
| `field_definitions[].key` | string | required | The key/name of the field (e.g., "title", "author", "isbn"). |
| `field_definitions[].required` | boolean | — | If true, this field must be provided for every document added to the collection. Documents missing required fields will be rejected at upload time. |
| `field_definitions[].inject_into_chunk` | boolean | — | If true, this field's value will be injected at the start of each chunk generated from documents (for contextual retrieval). Improves retrieval accuracy by providing context about the document. |
| `field_definitions[].unique` | boolean | — | If true, this field's value must be unique across all documents within this collection. Duplicate values will be rejected. |
| `field_definitions[].description` | string | — | Optional description of what this field represents. |
| `collection_description` | string | — | Optional description of the collection. |

## Notes

- Response Body: this is the collection object, shared by the get and list (as `collections[]`) responses.
- Collection management uses `https://management-api.x.ai` with `Authorization: Bearer <your xAI Management API key>` (a Management API key, not an inference API key); see [management-api-guide.md](./management-api-guide.md).
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-list.md](./collections-list.md)
- [collections-get.md](./collections-get.md)
- [collections-update.md](./collections-update.md)
- [collections-search.md](./collections-search.md)
