---
source: https://docs.grok.com/developers/files/collections/api
---

# Collections management key

The Collections API at `management-api.x.ai` requires a Management API Key with the `AddFileToCollection` permission.

## Signature / Usage

```python
import os
from xai_sdk import Client
client = Client(
    api_key=os.getenv("XAI_API_KEY"),
    management_api_key=os.getenv("XAI_MANAGEMENT_API_KEY"),
    timeout=3600,
)

collection = client.collections.create(
    name="SEC Filings",
)

print(collection)
```

## Notes

### Creating a management key

1. Navigate to the Management Keys section in the Grok Console (https://console.x.ai/team/default/settings/management-keys).
2. Click Create Management Key.
3. Select the `AddFileToCollection` permission (required for uploading documents to collections) along with any other permissions you need.
4. For operations other than uploading documents (creating, updating, or deleting collections), enable the corresponding permissions in the Collections Endpoint group.
5. Copy and securely store the key.

- Copy the Management API Key immediately after creation; it cannot be viewed again.
- Collection management calls use `https://management-api.x.ai/v1/collections` with `Authorization: Bearer $XAI_MANAGEMENT_API_KEY`; uploading files and searching use `https://api.x.ai/v1` with the regular `XAI_API_KEY`.
- Source: https://docs.grok.com/developers/files/collections/api (retrieved 2026-12-07)

## Related

- [manage-collections.md](./manage-collections.md)
- [collection-documents.md](./collection-documents.md)
