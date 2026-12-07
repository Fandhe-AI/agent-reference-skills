---
source: https://docs.grok.com/developers/rest-api-reference/collections/collection
---

# DELETE /v1/collections/{collection_id}

Delete a specific collection.

## Signature / Usage

```
DELETE /v1/collections/{collection_id}
```

Response example:

```json
{}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `collection_id` | string | required | The ID of the collection to delete. |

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

- [collections-get.md](./collections-get.md)
- [collections-create.md](./collections-create.md)
