---
source: https://docs.grok.com/developers/files/public-urls
---

# Public URL expiry and idempotency

Optionally set an expiry on a public URL at creation time via `expires_after`; creation is idempotent per file.

## Signature / Usage

```bash
# 1. Indefinite — file has no expiry.
# Must call POST /public-url/revoke to explicitly revoke.
curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" -d '{}'
# {"public_url":"..."} <- no expires_at field

# 2. URL-bound (24h)
curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"expires_after": 86400}'
# {"public_url":"...","expires_at":1755600000}

# 3. Inherited: upload with file expiration, then create with no expires_after
FILE_ID=$(curl -s https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F expires_after=7200 \
  -F purpose=assistants \
  -F file=@/path/to/photo.png | jq -r '.id')

curl -s -X POST "https://api.x.ai/v1/files/$FILE_ID/public-url" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" -d '{}'
# {"public_url":"...","expires_at":<matches file expiry>}
```

### xAI SDK

```python
import os
from datetime import timedelta
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))
file = client.files.upload("/path/to/photo.png")

# 1. Indefinite: omit expires_after on a file with no expiry.
# Must call revoke_public_url to explicitly revoke the public URL.
resp = client.files.create_public_url(file.id)
assert not resp.HasField("expires_at")

# 2. URL-bound: pass expires_after as int seconds or a timedelta
resp = client.files.create_public_url(file.id, expires_after=timedelta(hours=24))
print(f"Expires at: {resp.expires_at.seconds}")

# 3. Inherited: file has its own expiration, omit expires_after on the URL
ttl_file = client.files.upload(
    b"\x89PNG\r\n\x1a\n" + b"\x00" * 32,
    filename="short-lived.png",
    expires_after=timedelta(hours=2),
)
resp = client.files.create_public_url(ttl_file.id)
# resp.expires_at matches the file's expires_at
```

### Idempotency

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))
file_id = "file_abc123"

# First call creates the URL
resp1 = client.files.create_public_url(file_id, expires_after=86400)  # 1 day

# Second call returns the same URL, no re-upload
resp2 = client.files.create_public_url(file_id, expires_after=86400)
assert resp1.public_url == resp2.public_url

# Calling again with a different expires_after extends/shortens the expiry
# while keeping the same URL
resp3 = client.files.create_public_url(file_id, expires_after=604800)  # 7 days
assert resp1.public_url == resp3.public_url
assert resp3.expires_at.seconds > resp1.expires_at.seconds
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `expires_after` | seconds | Optional. Between `3600` seconds (1 hour) and `2592000` seconds (30 days). Must not exceed the file's remaining lifetime, otherwise the request is rejected. |

### Effective expiry

| File expiration | `expires_after` | Result |
|-----------------|-----------------|--------|
| none | omitted | URL never expires; lives until you call `revoke_public_url` or delete the underlying file. |
| none | `N` | URL auto-revokes `N` seconds from now. The file itself is untouched. |
| at time `T` | omitted | URL inherits the file's expiry; both disappear at `T`. |
| at time `T` | `N` | URL auto-revokes `N` seconds from now. `N` must be ≤ the file's remaining lifetime, otherwise the request is rejected. |

## Notes

- Once the deadline passes, the URL is automatically revoked: subsequent requests return `404`, with no follow-up API call needed. The underlying file is unaffected and remains available through the authenticated Files API.
- A public URL can never outlive its file.
- A file can have at most one active public URL at a time. Calling `create_public_url` on a file that already has one returns the existing URL; a different `expires_after` on a subsequent call updates the existing URL's expiry in place and the token stays the same.
- Source: https://docs.grok.com/developers/files/public-urls (retrieved 2026-12-07)

## Related

- [public-urls.md](./public-urls.md)
- [upload-with-expiration.md](./upload-with-expiration.md)
- [revoke-public-url.md](./revoke-public-url.md)
