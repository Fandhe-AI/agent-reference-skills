---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# PUT /v1/collections/{collection_id}

Update collection's config.

## Signature / Usage

```
PUT /v1/collections/{collection_id}
```

Request example:

```json
{
  "collectionName": "SEC Filings (New)",
  "chunkConfiguration": {
    "tokensConfiguration": {
      "maxChunkSizeTokens": 1024,
      "chunkOverlapTokens": 200,
      "encodingName": "o200k_base"
    },
    "stripWhitespace": true,
    "injectNameIntoChunks": false
  },
  "collectionDescription": "Updated description of the collection"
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

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | required | The ID of the collection to update. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team that owns the document. If not provided, the team ID will be derived from your request credentials. |
| `collection_name` | string | — | Name of the collection. |
| `chunk_configuration` | object | — | Same fields and descriptions as `chunk_configuration` in the Request Body of [collections-create.md](./collections-create.md) (`chars_configuration`, `tokens_configuration`, `ast_configuration`, `table_configuration`, `markdown_tokens_configuration`, `markdown_chars_configuration`, `code_tokens_configuration`, `code_chars_configuration`, `bytes_configuration`, `strip_whitespace`, `inject_name_into_chunks`). |
| `field_definition_updates` | array\<object> | — | Field definition updates to apply to this collection (ADD or DELETE). |
| `field_definition_updates[].field_definition` | object | required | Definition of a field that can be attached to documents in a collection. Field definitions specify constraints and behaviors for document metadata within a collection. |
| `field_definition_updates[].field_definition.key` | string | required | The key/name of the field (e.g., "title", "author", "isbn"). |
| `field_definition_updates[].field_definition.required` | boolean | — | If true, this field must be provided for every document added to the collection. Documents missing required fields will be rejected at upload time. |
| `field_definition_updates[].field_definition.inject_into_chunk` | boolean | — | If true, this field's value will be injected at the start of each chunk generated from documents (for contextual retrieval). Improves retrieval accuracy by providing context about the document. |
| `field_definition_updates[].field_definition.unique` | boolean | — | If true, this field's value must be unique across all documents within this collection. Duplicate values will be rejected. |
| `field_definition_updates[].field_definition.description` | string | — | Optional description of what this field represents. |
| `field_definition_updates[].operation` | "FIELD_DEFINITION_ADD" \| "FIELD_DEFINITION_DELETE" | — | Operation to perform on a collection's field definition. - FIELD_DEFINITION_ADD: Add a new field definition or update an existing one. If the field key already exists, the definition will be updated. Note: New fields with `required=true` are not allowed (existing documents would fail validation). - FIELD_DEFINITION_DELETE: Delete an existing field definition. CASCADE behavior: Also removes the field value from all documents in the collection. |
| `collection_description` | string | — | Optional description of the collection. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| (response body) | object | — | Fields identical to the collection object in the Response Body of [collections-create.md](./collections-create.md). |

## Notes

- The official request example uses camelCase keys (`collectionName`, `chunkConfiguration`, ...) while the Request Body schema above lists snake_case names; the example is reproduced as published.
- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-get.md](./collections-get.md)
- [collections-create.md](./collections-create.md)
