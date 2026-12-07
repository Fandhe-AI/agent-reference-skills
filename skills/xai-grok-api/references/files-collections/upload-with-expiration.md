---
source: https://docs.grok.com/developers/files/managing-files
---

# Upload with expiration (TTL)

Set `expires_after` at upload time to have the platform automatically delete a file after a fixed window.

## Signature / Usage

```bash
# -F fields are sent in declaration order.
# expires_after must come before file in the form body.
curl https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F expires_after=86400 \
  -F purpose=assistants \
  -F file=@/path/to/document.pdf
```

### xAI SDK

```python
import os
from datetime import timedelta
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Upload a file that will be auto-deleted in 24 hours.
# expires_after accepts an int (seconds) or a datetime.timedelta.
file = client.files.upload(
    "/path/to/document.pdf",
    expires_after=timedelta(hours=24),
)

print(f"File ID: {file.id}")
print(f"Expires at: {file.expires_at.ToDatetime()}")
```

### OpenAI SDK

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

# expires_after follows the OpenAI shape: an object anchored at "created_at".
with open("/path/to/document.pdf", "rb") as f:
    file = client.files.create(
        file=f,
        purpose="assistants",
        expires_after={"anchor": "created_at", "seconds": 86400},  # 24 hours
    )

print(f"File ID: {file.id}")
print(f"Expires at: {file.expires_at}")  # Unix seconds, 24h from now
```

### Python requests

```python
import os
import requests

url = "https://api.x.ai/v1/files"
headers = {
    "Authorization": f"Bearer {os.getenv('XAI_API_KEY')}"
}

# expires_after MUST appear before file in the multipart body — see the note below.
with open("/path/to/document.pdf", "rb") as f:
    response = requests.post(
        url,
        headers=headers,
        data=[
            ("expires_after", "86400"),  # 24 hours in seconds
            ("purpose", "assistants"),
        ],
        files={"file": f},
    )

file_data = response.json()
print(f"File ID: {file_data['id']}")
print(f"Expires at: {file_data['expires_at']}")
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `expires_after` | seconds (int) | Seconds from upload time. Must be between `3600` (1 hour) and `2592000` (30 days), inclusive. Omit to keep the file permanently. |

## Notes

- Files default to permanent storage until deleted. TTL is useful for short-lived attachments, ephemeral session data, and compliance windows.
- The response includes `expires_at`, the absolute UTC timestamp at which the file will be deleted. After that time the file no longer appears in list responses, retrieving its metadata or content returns `not found`, and it can no longer be referenced by `id` in chat attachments.
- The file can also be deleted manually at any time before its TTL elapses.
- Multipart field ordering matters: `expires_after` must appear before the `file` field in the multipart body. Requests that send `expires_after` after `file` are rejected with `400`.
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)

## Related

- [upload-files.md](./upload-files.md)
- [public-url-expiry.md](./public-url-expiry.md)
- [file-object.md](./file-object.md)
