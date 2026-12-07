---
source: https://docs.grok.com/developers/files/collections/metadata
---

# Metadata fields

Attach structured attributes to documents in a collection for filtered retrieval, contextual embeddings, and data integrity constraints.

## Signature / Usage

Define metadata fields using `field_definitions` when creating a collection:

```bash
curl -X POST "https://management-api.x.ai/v1/collections" \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "collection_name": "research_papers",
    "field_definitions": [
      { "key": "author", "required": true },
      { "key": "year", "required": true, "unique": true },
      { "key": "title", "inject_into_chunk": true }
    ]
  }'
```

Include metadata as a JSON object in the `fields` parameter when uploading documents:

```bash
curl -X POST "https://management-api.x.ai/v1/collections/{collection_id}/documents" \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY" \
  -F "name=paper.pdf" \
  -F "data=@paper.pdf" \
  -F "content_type=application/pdf" \
  -F 'fields={"author": "Sandra Kim", "year": "2024", "title": "Q3 Revenue Analysis"}'
```

## Options / Props

### Field definition options

| Option | Description |
|--------|-------------|
| `required` | Document uploads must include this field. Defaults to `false`. |
| `unique` | Only one document in the collection can have a given value for this field. Defaults to `false`. |
| `inject_into_chunk` | Prepends this field's value to every embedding chunk, improving retrieval by providing context. Defaults to `false`. |

## Notes

- Filtered retrieval narrows search results to documents matching criteria (e.g., `author="Sandra Kim"`); contextual embeddings inject metadata into chunks (e.g., prepending the document title to each chunk); data integrity constraints enforce required fields or uniqueness.
- Source: https://docs.grok.com/developers/files/collections/metadata (retrieved 2026-12-07)

## Related

- [metadata-filters.md](./metadata-filters.md)
- [collection-documents.md](./collection-documents.md)
- [manage-collections.md](./manage-collections.md)
