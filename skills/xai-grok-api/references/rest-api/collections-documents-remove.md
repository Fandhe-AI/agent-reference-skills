---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# DELETE /v1/collections/{collection_id}/documents/{file_id}

Remove document from collection.

## Signature / Usage

```
DELETE /v1/collections/{collection_id}/documents/{file_id}
```

Response example:

```json
{}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | required | The ID of the collection the document will be remove from. |
| `file_id` | string | required | The file ID of the document to use for this request. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | — | The ID of the team that owns the collection. If not provided, the team ID will be derived from your request credentials. |

## Notes

- Uses `https://management-api.x.ai` with a Management API key.
- The official page provides no curl example for this endpoint.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections/collection (retrieved 2026-12-07)

## Related

- [collections-documents-add.md](./collections-documents-add.md)
- [collections-documents-get.md](./collections-documents-get.md)
