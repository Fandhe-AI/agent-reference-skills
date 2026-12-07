---
source: https://docs.grok.com/developers/rest-api-reference/files
---

# Files REST API overview

The Files API lets you upload, manage, and retrieve files for use with Grok models. Files can be attached to chat messages for document understanding, or added to collections for semantic search.

## Signature / Usage

```
Authorization: Bearer <your xAI API key>
```

## Options / Props

| Name | Description | Path |
| --- | --- | --- |
| Upload | Upload files | [files-upload.md](./files-upload.md), [files-initialize.md](./files-initialize.md), [files-upload-chunks.md](./files-upload-chunks.md) |
| Manage | List, get, update, delete files | [files-list.md](./files-list.md), [files-get.md](./files-get.md), [files-update.md](./files-update.md), [files-delete.md](./files-delete.md) |
| Download | Retrieve file content | [files-content-get.md](./files-content-get.md) |

## Notes

- The base URL for all file operations is `https://api.x.ai`.
- Files can be added to collections with [collections-documents-add.md](./collections-documents-add.md).
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/files (retrieved 2026-12-07)

## Related

- [overview.md](./overview.md)
- [collections-overview.md](./collections-overview.md)
