---
source: https://docs.grok.com/developers/files/managing-files
---

# List files

Retrieve a list of uploaded files with pagination and sorting options.

## Signature / Usage

```bash
curl https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### xAI SDK with pagination and sorting

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# List files with pagination and sorting
response = client.files.list(
    limit=10,
    order="desc",
    sort_by="created_at"
)

for file in response.data:
    expires = file.expires_at.ToDatetime() if file.HasField("expires_at") else "never"
    print(f"File: {file.filename} (ID: {file.id}, Size: {file.size} bytes, Expires: {expires})")
```

### Paginating through all files

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Walk every page until the API stops returning a pagination token.
page_size = 100
token = None
all_files = []

while True:
    response = client.files.list(
        limit=page_size,
        order="desc",
        sort_by="created_at",
        pagination_token=token,
    )
    all_files.extend(response.data)
    token = response.pagination_token
    if not token:
        break

print(f"Total files: {len(all_files)}")
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `limit` | — | Maximum number of files to return. If not specified, uses the server default of 100. Maximum is 100. |
| `order` | — | Sort order. Either `"asc"` (ascending) or `"desc"` (descending). Defaults to `"desc"`. |
| `sort_by` | — | Field to sort by. Options: `"created_at"`, `"filename"`, or `"size"`. Defaults to `"filename"`. |
| `pagination_token` | — | Pass the `pagination_token` returned by the previous response to fetch the next page. Omit it for the first page. |

## Notes

- When more files remain, the response includes a `pagination_token`. On the last page it is `null` or empty.
- The List endpoint returns at most `limit` files per call (capped at 100). To enumerate every file, keep calling with the `pagination_token` from the previous response until the response no longer includes one.
- A `filter` parameter on list also exists (e.g. to find files with an active public URL); see `public-urls.md`.
- Source: https://docs.grok.com/developers/files/managing-files (retrieved 2026-12-07)

## Related

- [get-file-metadata.md](./get-file-metadata.md)
- [file-object.md](./file-object.md)
- [public-urls.md](./public-urls.md)
