# files-collections

| Name | Description | Path |
| --- | --- | --- |
| Files overview | Attach files to chat messages by public URL or file ID; attaching files activates the `attachment_search` tool. | [overview.md](./overview.md) |
| Upload files | Upload private files to the Files API from a file path, raw bytes, or a file handle, then reference them by ID. | [upload-files.md](./upload-files.md) |
| Upload with expiration (TTL) | Set `expires_after` at upload time so the platform deletes the file automatically after a fixed window. | [upload-with-expiration.md](./upload-with-expiration.md) |
| List files | Retrieve uploaded files with pagination and sorting options. | [list-files.md](./list-files.md) |
| Get file metadata | Retrieve detailed information about a specific file by ID. | [get-file-metadata.md](./get-file-metadata.md) |
| Get file content | Download the raw bytes of an uploaded file. | [get-file-content.md](./get-file-content.md) |
| Delete files | Remove files when they are no longer needed. | [delete-file.md](./delete-file.md) |
| File object and limits | The file object returned by Files API endpoints, plus size, retention and format considerations. | [file-object.md](./file-object.md) |
| Public URLs | Turn a stored file into a permanent, shareable link that anyone can open without an API key. | [public-urls.md](./public-urls.md) |
| Public URL expiry and idempotency | Optionally set an expiry on a public URL at creation via `expires_after`; creation is idempotent per file. | [public-url-expiry.md](./public-url-expiry.md) |
| Revoke a public URL | Invalidate a file's public URL and clear it from the file's metadata. | [revoke-public-url.md](./revoke-public-url.md) |
| Collections overview | Persistent document storage with an embedding index and semantic search across many documents, for RAG. | [collections-overview.md](./collections-overview.md) |
| Collections management key | The Collections API requires a Management API Key with the `AddFileToCollection` permission. | [collections-management-key.md](./collections-management-key.md) |
| Manage collections | Create, list, view, update, and delete collections through the management API or xAI SDK. | [manage-collections.md](./manage-collections.md) |
| Collection documents | Upload documents to a collection (optionally with metadata fields) and delete documents from it. | [collection-documents.md](./collection-documents.md) |
| Search collection documents | Search documents in one or more collections with keyword, semantic, or hybrid retrieval. | [search-collection-documents.md](./search-collection-documents.md) |
| Metadata fields | Attach structured attributes to collection documents for filtered retrieval and data integrity constraints. | [metadata-fields.md](./metadata-fields.md) |
| Metadata filters (AIP-160) | Use the `filter` parameter on document search to restrict results by metadata using AIP-160 filter syntax. | [metadata-filters.md](./metadata-filters.md) |
