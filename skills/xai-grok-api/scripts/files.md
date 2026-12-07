---
source: https://docs.grok.com/developers/files/managing-files
---

# Files

Upload, list, inspect, download, and delete files, and manage public URLs with curl.

## Signature / Usage

### Upload a file

```bash
curl https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F file=@/path/to/your/document.pdf \
  -F purpose=assistants
```

### Upload a file with expiration (TTL)

`expires_after` must be between `3600` and `2592000` seconds and must come before the `file` field.

```bash
# -F fields are sent in declaration order.
# expires_after must come before file in the form body.
curl https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F expires_after=86400 \
  -F purpose=assistants \
  -F file=@/path/to/document.pdf
```

### List files

```bash
curl https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Get file metadata

```bash
curl https://api.x.ai/v1/files/file-abc123 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Download file content

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -f https://api.x.ai/v1/files/file-abc123/content \
  -H "Authorization: Bearer $XAI_API_KEY" \
  --output downloaded.pdf
```

### Delete a file

> **Warning**: Deleting a file is permanent, and it also revokes any public URL of that file.

```bash
curl -X DELETE https://api.x.ai/v1/files/file-abc123 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Create and revoke a public URL

Requires `jq`.

```bash
# 1. Upload (or reference an existing) file
FILE_ID=$(curl -s https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F purpose=assistants \
  -F file=@/path/to/diagram.png | jq -r '.id')

# 2. Create the public URL (empty JSON body uses defaults)
curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
# {"public_url":"https://files-cdn.x.ai/<token>/file_abc123.png"}

# 3. When you're done sharing, revoke
curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url/revoke" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Create a public URL that expires after 24 hours

```bash
curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"expires_after": 86400}'
```

### Revoke a public URL

> **Warning**: Revocation breaks the link for everyone who has it; a new URL gets a fresh token.

```bash
curl -s -X POST "https://api.x.ai/v1/files/file_abc123/public-url/revoke" \
  -H "Authorization: Bearer $XAI_API_KEY"
# {"id":"file_abc123","revoked":true,"public_url":"https://files-cdn.x.ai/..."}
```

### List files that have a public URL

```bash
# URL-encode the filter
curl -s "https://api.x.ai/v1/files?filter=public_url%20!%3D%20null" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

## Notes

- Source inconsistency: the `POST /v1/files` REST reference (https://docs.grok.com/developers/rest-api-reference/files/upload, retrieved 2026-12-07) says "Maximum file size: 50 MB", while the Files guides (https://docs.grok.com/developers/files and https://docs.grok.com/developers/files/managing-files, retrieved 2026-12-07) say 512 MB per file. Keep uploads within 50 MB if you need a size both sources allow.
- Maximum file size is 512 MB per file; public URLs support files up to 50 MiB of PNG, JPEG, GIF, WebP, MP4, WebM, or PDF, with up to 1,000 active public URLs per team.
- `file-abc123`, `file_abc123`, and `$FILE_ID` are placeholders from the source.
- Adapted from the official docs: `-f` is added to the `curl` commands that write the response to a file with `--output`, so an HTTP error (for example `401` or `429`) makes `curl` fail instead of saving the JSON error body under an audio or document file name.
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/files/public-urls (retrieved 2026-12-07)

## Related

- [collections](./collections.md)
- [batch](./batch.md)
