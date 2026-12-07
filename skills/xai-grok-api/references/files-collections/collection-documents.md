---
source: https://docs.grok.com/developers/files/collections/api
---

# Collection documents

Upload documents to a collection (optionally with metadata fields) and delete documents from it.

## Signature / Usage

### Upload (two steps)

Uploading a document to a collection is a two-step process: upload the file to the Grok API, then add the uploaded file to your collection.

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

xAI SDK (single call):

```python
# ... Create client
with open("tesla-20241231.html", "rb") as file:
    file_data = file.read()

document = client.collections.upload_document(
    collection_id="collection_dbc087b1-6c99-493d-86c6-b401fee34a9d",
    name="tesla-20241231.html",
    data=file_data,
)
print(document)
```

### Upload with metadata fields

```bash
curl https://management-api.x.ai/v1/collections/collection_dbc087b1-6c99-493d-86c6-b401fee34a9d/documents \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY" \
  -F "name=paper.pdf" \
  -F "data=@paper.pdf" \
  -F "content_type=application/pdf" \
  -F 'fields={"author": "Sandra Kim", "year": "2024", "title": "Q3 Revenue Analysis"}'
```

```python
# ... Create client
with open("paper.pdf", "rb") as file:
    file_data = file.read()

document = client.collections.upload_document(
    collection_id="collection_dbc087b1-6c99-493d-86c6-b401fee34a9d",
    name="paper.pdf",
    data=file_data,
    fields={
        "author": "Sandra Kim",
        "year": "2024",
        "title": "Q3 Revenue Analysis"
    },
)
print(document)
```

### Delete a document

```bash
curl https://management-api.x.ai/v1/collections/collection_dbc087b1-6c99-493d-86c6-b401fee34a9d/documents/file_55a709d4-8edc-4f83-84d9-9f04fe49f832 \
  -X DELETE \
  -H "Authorization: Bearer $XAI_MANAGEMENT_API_KEY"
```

```python
# ... Create client

client.collections.remove_document(
    collection_id="collection_dbc087b1-6c99-493d-86c6-b401fee34a9d",
    file_id="file_55a709d4-8edc-4f83-84d9-9f04fe49f832",
)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `name` | — | Document name (multipart field / `name` argument). |
| `data` | — | File content. |
| `content_type` | — | Content type, e.g. `application/pdf`. |
| `fields` | — | Metadata fields as a JSON object. The collection must have these fields set in `field_definitions` when created or updated. |

## Notes

- Maximum file size is 100MB and credits are required in the account (see `collections-overview.md`).
- Adapted from the official docs: the `curl` URL that expands a shell variable holding an ID is double-quoted (`"https://.../${COLLECTION_ID}/documents/${FILE_ID}"` form), so a value taken from an API response is not word-split or glob-expanded.
- Source: https://docs.grok.com/developers/files/collections/api (retrieved 2026-12-07)

## Related

- [metadata-fields.md](./metadata-fields.md)
- [search-collection-documents.md](./search-collection-documents.md)
- [upload-files.md](./upload-files.md)
