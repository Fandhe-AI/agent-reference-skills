---
source: https://docs.grok.com/developers/files/managing-files
---

# Get file content

Download the raw bytes of an uploaded file.

## Signature / Usage

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -f https://api.x.ai/v1/files/file-abc123/content \
  -H "Authorization: Bearer $XAI_API_KEY" \
  --output downloaded.pdf
```

### xAI SDK

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Returns the complete file content as bytes.
content = client.files.content("file-abc123")

# Save to disk
with open("downloaded.pdf", "wb") as f:
    f.write(content)

print(f"Saved {len(content)} bytes")
```

### OpenAI SDK

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

# Stream content straight to disk
client.files.content("file-abc123").write_to_file("downloaded.pdf")
```

### Python requests (streaming)

```python
import os
import requests

file_id = "file-abc123"
url = f"https://api.x.ai/v1/files/{file_id}/content"
headers = {"Authorization": f"Bearer {os.getenv('XAI_API_KEY')}"}

# Stream to disk so large files don't sit in memory
with requests.get(url, headers=headers, stream=True) as response:
    response.raise_for_status()
    with open("downloaded.pdf", "wb") as f:
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            f.write(chunk)
```

## Notes

- The endpoint streams the response, so it works for files of any supported size without buffering the whole payload in memory at the API layer.
- This authenticated `GET /v1/files/{file_id}/content` endpoint is the recommended way to gate access (for example, only logged-in users) by serving a private file through your own backend, instead of a public URL.
- Adapted from the official docs: `-f` is added to the `curl` commands that write the response to a file with `--output`, so an HTTP error (for example `401` or `429`) makes `curl` fail instead of saving the JSON error body under an audio or document file name.
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)

## Related

- [get-file-metadata.md](./get-file-metadata.md)
- [public-urls.md](./public-urls.md)
