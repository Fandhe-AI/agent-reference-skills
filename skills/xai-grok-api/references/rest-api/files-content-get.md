---
source: https://docs.grok.com/developers/rest-api-reference/files/download
---

# GET /v1/files/{file_id}/content

Download the contents of a file as a stream of raw bytes. The response `Content-Type` is `application/octet-stream`. Use this for the binary payload; use `GET /v1/files/{file_id}` for metadata only.

## Signature / Usage

```
GET /v1/files/{file_id}/content
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `file_id` | string | required | The file's `id` to download. |

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `format` | "original" \| "text" | — | Format of the downloaded content. |

## Notes

- The official page provides no curl example or response example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/files/download (retrieved 2026-12-07)

## Related

- [files-get.md](./files-get.md)
- [files-delete.md](./files-delete.md)
