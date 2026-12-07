---
source: https://docs.grok.com/developers/rest-api-reference/collections
---

# Collections REST API overview

The Collections API allows you to manage your Collections `documents` and `collections` programmatically.

## Signature / Usage

```
Authorization: Bearer <your xAI Management API key>
```

## Options / Props

| Name | Description | Path |
| --- | --- | --- |
| Collection Management | Create, list, get, update, delete collections; add, list, get, regenerate, remove, batch-get documents | [collections-create.md](./collections-create.md), [collections-list.md](./collections-list.md), [collections-get.md](./collections-get.md), [collections-update.md](./collections-update.md), [collections-delete.md](./collections-delete.md), [collections-documents-add.md](./collections-documents-add.md), [collections-documents-list.md](./collections-documents-list.md), [collections-documents-get.md](./collections-documents-get.md), [collections-documents-regenerate.md](./collections-documents-regenerate.md), [collections-documents-remove.md](./collections-documents-remove.md), [collections-documents-batch-get.md](./collections-documents-batch-get.md) |
| Search in Collections | Search content within collections | [collections-search.md](./collections-search.md) |

## Notes

- The base url for `collection` management is shared with the Management API at `https://management-api.x.ai/v1/`. You have to authenticate using a Management API Key with the header `Authorization: Bearer <your xAI Management API key>`. See [management-api-guide.md](./management-api-guide.md).
- The base url for searching within `collections` is shared with the REST API at `https://api.x.ai`. You have to authenticate with the header `Authorization: Bearer <your xAI API key>`.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/collections (retrieved 2026-12-07)

## Related

- [overview.md](./overview.md)
- [files-overview.md](./files-overview.md)
