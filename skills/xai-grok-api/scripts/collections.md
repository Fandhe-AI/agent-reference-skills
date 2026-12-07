---
source: https://docs.grok.com/developers/files/collections/api
---

# Collections

Manage collections and their documents through the Management API host, and search them.

## Signature / Usage

### Create a collection

Requires a Management API Key in `XAI_MANAGEMENT_API_KEY` (with the `AddFileToCollection` permission for uploads).

```bash
curl https://management-api.x.ai/v1/collections \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY" \
  -d '{"collection_name": "SEC Filings"}'
```

### Create a collection with metadata fields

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

### List collections

```bash
curl https://management-api.x.ai/v1/collections \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY"
```

### View a collection

```bash
curl https://management-api.x.ai/v1/collections/collection_dbc087b1-6c99-493d-86c6-b401fee34a9d \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY"
```

### Update a collection

```bash
curl https://management-api.x.ai/v1/collections/collection_dbc087b1-6c99-493d-86c6-b401fee34a9d \
  -X PUT \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY" \
  -d '{"collection_name": "SEC Filings (New)"}'
```

### Upload a document (two steps)

Adapted (not in the official docs): The URL is double-quoted and the variable written as `${...}`, so a value taken from an API response is not word-split or glob-expanded.

```bash
# Step 1: Upload file
curl https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F file=@tesla-20241231.html

# Step 2: Add file to collection (use file_id from step 1)
curl -X POST "https://management-api.x.ai/v1/collections/${COLLECTION_ID}/documents/${FILE_ID}" \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY"
```

### Upload a document with metadata fields

```bash
curl https://management-api.x.ai/v1/collections/collection_dbc087b1-6c99-493d-86c6-b401fee34a9d/documents \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY" \
  -F "name=paper.pdf" \
  -F "data=@paper.pdf" \
  -F "content_type=application/pdf" \
  -F 'fields={"author": "Sandra Kim", "year": "2024", "title": "Q3 Revenue Analysis"}'
```

### Search documents

```bash
curl https://api.x.ai/v1/documents/search \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "query": "What were the key revenue drivers based on the SEC filings?",
    "source": {
      "collection_ids": ["collection_dbc087b1-6c99-493d-86c6-b401fee34a9d"]
    }
  }'
```

### Search with hybrid retrieval mode

```bash
curl https://api.x.ai/v1/documents/search \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
      "query": "What were the key revenue drivers based on the SEC filings?",
      "source": {
          "collection_ids": [
              "collection_dbc087b1-6c99-493d-86c6-b401fee34a9d"
          ]
      },
      "retrieval_mode": {"type": "hybrid"}
}'
```

### Search with a metadata filter

```bash
curl -X POST "https://api.x.ai/v1/documents/search" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "revenue growth",
    "source": { "collection_ids": ["collection_xxx"] },
    "filter": "author=\"Sandra Kim\" AND year>=2020"
  }'
```

### Delete a document from a collection

> **Warning**: Removing a document is destructive.

```bash
curl https://management-api.x.ai/v1/collections/collection_dbc087b1-6c99-493d-86c6-b401fee34a9d/documents/file_55a709d4-8edc-4f83-84d9-9f04fe49f832 \
  -X DELETE \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY"
```

### Delete a collection

> **Warning**: Deleting a collection is destructive.

```bash
curl https://management-api.x.ai/v1/collections/collection_dbc087b1-6c99-493d-86c6-b401fee34a9d \
  -X DELETE \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY"
```

## Notes

- The Management API key is separate from the API key; copy it at creation because it cannot be viewed again.
- Metadata filter wildcards are not supported; string comparisons are exact.
- `$COLLECTION_ID`, `$FILE_ID`, and `collection_xxx` are placeholders from the source.
- `$XAI_MANAGEMENT_API_KEY` is the source's name for the Management API key; `management-api.md` writes the same key as `<Your Management API Key>` or `$XAI_MANAGEMENT_KEY`, following its own sources.
- Adapted from the official docs: the `curl` URL that expands a shell variable holding an ID is double-quoted (`"https://.../${COLLECTION_ID}/documents/${FILE_ID}"` form), so a value taken from an API response is not word-split or glob-expanded.
- Source: https://docs.grok.com/developers/files/collections/api (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/files/collections/metadata (retrieved 2026-12-07)

## Related

- [files](./files.md)
- [management-api](./management-api.md)
