---
source: https://docs.grok.com/developers/files/public-urls
---

# Revoke a public URL

Invalidate a file's public URL and clear it from the file's metadata.

## Signature / Usage

```bash
curl -s -X POST "https://api.x.ai/v1/files/file_abc123/public-url/revoke" \
  -H "Authorization: Bearer $XAI_API_KEY"
# {"id":"file_abc123","revoked":true,"public_url":"https://files-cdn.x.ai/..."}

# Calling again is safe — returns revoked=false
curl -s -X POST "https://api.x.ai/v1/files/file_abc123/public-url/revoke" \
  -H "Authorization: Bearer $XAI_API_KEY"
# {"id":"file_abc123","revoked":false}
```

### xAI SDK

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Revoke a public URL
resp = client.files.revoke_public_url("file_abc123")
print(f"Revoked: {resp.revoked}")    # True
print(f"Was URL: {resp.public_url}") # the URL that just stopped working

# The file itself is still available via authenticated endpoints
file = client.files.get("file_abc123")
print(file.filename)

# Revoke is idempotent and safe to call on:
# - files that never had a public URL (returns revoked=False)
# - files whose URL was already revoked (returns revoked=False)
# - files that have been deleted
client.files.revoke_public_url("file_abc123")  # no-op, no error
```

## Notes

- The original file is untouched and continues to be accessible through authenticated endpoints.
- Revocation is all-or-nothing. A file can only have one public URL at a time, so revoking breaks the link for everyone who has it. If a link leaks to the wrong party, the only remedy is to revoke and create a new URL; the new one has a fresh token and the old URL stays permanently dead.
- Source: https://docs.grok.com/developers/files/public-urls (retrieved 2026-12-07)

## Related

- [public-urls.md](./public-urls.md)
- [public-url-expiry.md](./public-url-expiry.md)
- [delete-file.md](./delete-file.md)
