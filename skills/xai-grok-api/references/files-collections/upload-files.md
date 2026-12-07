---
source: https://docs.grok.com/developers/files/managing-files
---

# Upload files

Upload private files to the Files API from a file path, raw bytes, or an open file handle, then reference them by ID in chat.

## Signature / Usage

```bash
curl https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F file=@/path/to/your/document.pdf \
  -F purpose=assistants
```

### Upload from file path (OpenAI SDK)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

# Upload a file
with open("/path/to/your/document.pdf", "rb") as f:
    file = client.files.create(
        file=f,
        purpose="assistants"
    )

print(f"File ID: {file.id}")
print(f"Filename: {file.filename}")
```

### Upload from file path (xAI SDK)

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Upload a file from disk
file = client.files.upload("/path/to/your/document.pdf")

print(f"File ID: {file.id}")
print(f"Filename: {file.filename}")
print(f"Size: {file.size} bytes")
print(f"Created at: {file.created_at}")
```

### Upload from bytes

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Upload file content directly from bytes
content = b"This is my document content.\nIt can span multiple lines."
file = client.files.upload(content, filename="document.txt")

print(f"File ID: {file.id}")
print(f"Filename: {file.filename}")
```

### Upload from file object

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Upload a file directly from disk
file = client.files.upload(open("document.pdf", "rb"), filename="document.pdf")

print(f"File ID: {file.id}")
print(f"Filename: {file.filename}")
```

### Upload with progress tracking

Track upload progress for large files using callbacks or progress bars.

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Define a custom progress callback
def progress_callback(bytes_uploaded: int, total_bytes: int):
    percentage = (bytes_uploaded / total_bytes) * 100 if total_bytes else 0
    mb_uploaded = bytes_uploaded / (1024 * 1024)
    mb_total = total_bytes / (1024 * 1024)
    print(f"Progress: {mb_uploaded:.2f}/{mb_total:.2f} MB ({percentage:.1f}%)")

# Upload with progress tracking
file = client.files.upload(
    "/path/to/large-file.pdf",
    on_progress=progress_callback
)

print(f"Successfully uploaded: {file.filename}")
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `file` | — | The file to upload (multipart field). |
| `purpose` | — | Conventionally `"assistants"`; stored for OpenAI SDK compatibility and not interpreted. |
| `expires_after` | — | Optional TTL; see `upload-with-expiration.md`. |

## Notes

- Publicly accessible files can be referenced directly by URL in chat (see Attaching Files at https://docs.grok.com/developers/model-capabilities/files/chat-with-files#attaching-files); files that are not public must be uploaded.
- Uploaded files can also be viewed and managed on the Files page of the Grok Console.
- Maximum file size is 512 MB; see `file-object.md` for limits and supported formats.
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)

## Related

- [upload-with-expiration.md](./upload-with-expiration.md)
- [list-files.md](./list-files.md)
- [file-object.md](./file-object.md)
- [overview.md](./overview.md)
