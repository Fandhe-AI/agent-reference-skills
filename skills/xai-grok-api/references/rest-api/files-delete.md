---
source: https://docs.grok.com/developers/rest-api-reference/files/manage
---

# DELETE /v1/files/{file_id}

Delete a file by ID. After this returns, the file no longer appears in `GET /v1/files`, content download returns 404, and the ID can no longer be referenced in chat attachments.

## Signature / Usage

```
DELETE /v1/files/{file_id}
```

Response example:

```json
{
  "id": "file_a128090d-f0c9-4873-bd84-e499777e7417",
  "deleted": true
}
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `file_id` | string | required | The file's `id` to delete. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `deleted` | boolean | required | Whether the file was deleted. |
| `id` | string | required | The ID of the file. |
| `object` | string | required | The object type, which is always "file". Only included for compatibility. |

## Notes

- The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/files/manage (retrieved 2026-12-07)

## Related

- [files-get.md](./files-get.md)
- [files-list.md](./files-list.md)
