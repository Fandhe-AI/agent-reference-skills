---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# POST /v1/collections/{collection_id}/documents/{file_id}

Add a document to collection.

## Signature / Usage

```
POST /v1/collections/{collection_id}/documents/{file_id}
```

Request example:

```json
{
  "fields": {
    "type": "10-Q"
  }
}
```

Response example:

```json
{}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | required | The id of the collection this document will be added to. |
| `file_id` | string | required | The ID of the document to use for this request. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team the document belongs to. If not provided, the team ID will be derived from your request credentials. |
| `fields` | object | — | User-defined fields to add to this document in this new collection. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key. The `file_id` refers to a file uploaded with the Files API (see [files-upload.md](./files-upload.md)).
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-documents-list.md](./collections-documents-list.md)
- [collections-documents-remove.md](./collections-documents-remove.md)
