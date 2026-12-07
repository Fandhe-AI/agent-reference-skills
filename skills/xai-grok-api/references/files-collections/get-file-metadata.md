---
source: https://docs.grok.com/developers/files/managing-files
---

# Get file metadata

Retrieve detailed information about a specific file by ID.

## Signature / Usage

```bash
curl https://api.x.ai/v1/files/file-abc123 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### xAI SDK

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Get file metadata by ID
file = client.files.get("file-abc123")

print(f"Filename: {file.filename}")
print(f"Size: {file.size} bytes")
print(f"Created: {file.created_at}")
# expires_at is only set when the file was uploaded with expires_after
if file.HasField("expires_at"):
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

# Get file metadata
file = client.files.retrieve("file-abc123")

print(f"Filename: {file.filename}")
print(f"Size: {file.bytes} bytes")
# Unix seconds, or none if the file does not expire.
print(f"Expires at: {file.expires_at}")
```

## Notes

- Returns the `file` object described in `file-object.md`.
- `expires_at` is only set when the file was uploaded with `expires_after`.
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)

## Related

- [file-object.md](./file-object.md)
- [get-file-content.md](./get-file-content.md)
- [list-files.md](./list-files.md)
