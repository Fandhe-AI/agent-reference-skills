---
source: https://docs.grok.com/developers/files/managing-files
---

# Delete files

Remove files when they are no longer needed.

## Signature / Usage

```bash
curl -X DELETE https://api.x.ai/v1/files/file-abc123 \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### xAI SDK

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Delete a file
delete_response = client.files.delete("file-abc123")

print(f"Deleted: {delete_response.deleted}")
print(f"File ID: {delete_response.id}")
```

### OpenAI SDK

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

# Delete a file
delete_response = client.files.delete("file-abc123")

print(f"Deleted: {delete_response.deleted}")
print(f"File ID: {delete_response.id}")
```

## Notes

- Delete files when no longer needed to manage storage.
- Deleting a file automatically revokes its public URL (see `public-urls.md`).
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)

## Related

- [upload-files.md](./upload-files.md)
- [revoke-public-url.md](./revoke-public-url.md)
