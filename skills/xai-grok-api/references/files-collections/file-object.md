---
source: https://docs.grok.com/developers/files/managing-files
---

# File object and limits

The `file` object shape returned by every Files API endpoint that returns metadata (Upload, List, Get Metadata), plus size, retention, and format considerations.

## Signature / Usage

```bash
curl https://api.x.ai/v1/files/file-abc123 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Unique file identifier (e.g. `file_a128090d-f0c9-4873-bd84-e499777e7417`). Use this anywhere a `file_id` is expected, including chat attachments. |
| `filename` | string | Original filename you supplied at upload time. |
| `bytes` | integer | File size in bytes. |
| `created_at` | integer | Upload time as a Unix timestamp (seconds). |
| `expires_at` | integer or null | Unix timestamp at which the file will be deleted. `null` for permanent files; set when the file was uploaded with `expires_after`. |
| `object` | string | Always `"file"`. Returned for OpenAI compatibility. |
| `purpose` | string | Echoes the `purpose` value sent at upload time. SpaceXSI does not enforce or interpret this field; it is stored for OpenAI SDK compatibility. Setting `"assistants"` is the conventional choice. |

## Notes

- Source inconsistency: the `POST /v1/files` REST reference (https://docs.grok.com/developers/rest-api-reference/files/upload, retrieved 2026-12-07) says "Maximum file size: 50 MB", while the Files guides (https://docs.grok.com/developers/files and https://docs.grok.com/developers/files/managing-files, retrieved 2026-12-07) say 512 MB per file. Keep uploads within 50 MB if you need a size both sources allow.
### Limitations and considerations

- Maximum file size: 512 MB per file. Larger files may take longer to process.
- Cleanup: delete files when no longer needed to manage storage.
- Access: files are scoped to your team/organization.
- Supported formats: while many text-based formats are supported, the system works best with structured documents (clear sections, headings), plain text and Markdown, and documents with clear information hierarchy.
- Supported file types include plain text (.txt), Markdown (.md), code files (.py, .js, .java, etc.), CSV (.csv), JSON (.json), PDF (.pdf), and many other text-based formats.
- The xAI SDK examples in the source use `file.size` and the OpenAI SDK examples use `file.bytes` for the size field.
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)

## Related

- [get-file-metadata.md](./get-file-metadata.md)
- [list-files.md](./list-files.md)
- [upload-files.md](./upload-files.md)
