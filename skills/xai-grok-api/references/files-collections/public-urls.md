---
source: https://docs.grok.com/developers/files/public-urls
---

# Public URLs

Turn a file stored in the Files API into a permanent, shareable link on the SpaceXSI CDN that anyone can open without an API key.

## Signature / Usage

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

### xAI SDK

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# 1. Upload (or reference an existing) file
file = client.files.upload("/path/to/diagram.png")

# 2. Create the public URL
resp = client.files.create_public_url(file.id)

print(resp.public_url)
# https://files-cdn.x.ai/<token>/file_abc123.png

# 3. When you're done sharing, revoke it
client.files.revoke_public_url(file.id)
```

### Finding files with a public URL

`get_file` and `list_files` always return the current public URL state of a file; `public_url` and `public_url_expires_at` are populated on every file with an active public URL. Use the `filter` parameter on `list_files` to find files with or without an active public URL.

```bash
# URL-encode the filter
curl -s "https://api.x.ai/v1/files?filter=public_url%20!%3D%20null" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# All files that currently have a public URL
with_url = client.files.list(filter="public_url != null")
for f in with_url.data:
    print(f.id, f.filename)

# All files that do not currently have a public URL
without_url = client.files.list(filter="public_url = null")
```

## Options / Props

### Limitations

| Constraint | Value |
|------------|-------|
| Maximum file size | 50 MiB. Larger files remain available through the authenticated Files API but cannot be made public. |
| Eligible content types | `image/png` (`.png`), `image/jpeg` (`.jpg`, `.jpeg`), `image/gif` (`.gif`), `image/webp` (`.webp`), `video/mp4` (`.mp4`), `video/webm` (`.webm`), `application/pdf` (`.pdf`) |
| Expiry | Between 1 hour and 30 days; a public URL can never outlive its file. |
| URLs per file | One public URL per file at a time. |
| URLs per team | Up to 1,000 active public URLs per team. Revoke URLs you no longer need before creating new ones. |

## Notes

- Files uploaded through the Files API are private by default; fetching them requires your API key.
- You can revoke at any time with a single API call, or auto-expire by setting `expires_after` (1 hour up to 30 days), or let the URL inherit the file's own expiry so both vanish together.
- Creating a public URL does not modify the underlying private file, and revoking it does not delete the file; the two lifecycles are independent.
- To gate access (e.g. only logged-in users), keep the file private and serve it through your own backend using the authenticated `GET /v1/files/{file_id}/content` endpoint.
- Public URLs can only be created for files that already exist in Files API storage. You cannot create a public URL during upload; upload first, then call `create_public_url` (or use `storage_options.public_url` on an image or video request, which creates one in the same request that produces the asset).
- Deleting the file revokes the public URL automatically; a public URL cannot stay alive after the file is deleted (manually or by expiration).
- `create_public_url` is idempotent and returns the same URL on repeat calls. After a revoke, the next `create_public_url` issues a new token; any previously shared URL becomes permanently invalid.
- Source: https://docs.grok.com/developers/files/public-urls (retrieved 2026-12-07)

## Related

- [public-url-expiry.md](./public-url-expiry.md)
- [revoke-public-url.md](./revoke-public-url.md)
- [get-file-content.md](./get-file-content.md)
- Files API integration for image & video requests: https://docs.grok.com/developers/model-capabilities/imagine/files
- Files API Reference: https://docs.grok.com/developers/rest-api-reference/files
