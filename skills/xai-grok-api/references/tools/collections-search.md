---
source: https://docs.grok.com/developers/tools/collections-search
---

# Collections Search

The collections search tool lets Grok search your uploaded knowledge bases (collections) and synthesize answers across documents.

## Signature / Usage

```python
import os
from openai import OpenAI

# Using OpenAI SDK with xAI API (requires pre-created collection)
api_key = os.getenv("XAI_API_KEY")
client = OpenAI(
    api_key=api_key,
    base_url="https://api.x.ai/v1",
)

# Note: You must create the collection and upload documents first using either the xAI console (console.x.ai) or the xAI SDK
# The collection_id below should be replaced with your actual collection ID
response = client.responses.create(
    model="grok-4.7",
    input=[
        {
            "role": "user",
            "content": "How many consumer vehicles did Tesla produce in total in 2024 and 2025? Show your working and cite your sources.",
        },
    ],
    tools=[
        {
            "type": "file_search",
            "vector_store_ids": ["your_collection_id_here"],  # Replace with actual collection ID
            "max_num_results": 10
        },
        {"type": "code_interpreter"},  # Enable code execution for calculations
    ],
)

print(response)
```

xAI SDK tool setup:

```python
    chat = client.chat.create(
        model="grok-4.7",  # Use a reasoning model for better analysis
        tools=[
            collections_search(
                collection_ids=[response.collection_id],
            ),
            code_execution(),
        ],
        include=["verbose_streaming"],
    )
```

Citation URI format:

```
collections://collection_id/files/file_id
```

## Options / Props

| SDK/API | Tool Name | Description |
| --- | --- | --- |
| xAI SDK | `collections_search` | Native xAI SDK implementation |
| OpenAI Responses API | `file_search` | Compatible with OpenAI's API format |

## Notes

- For an introduction to Collections, see the official Collections documentation (`/developers/files/collections`).
- The official end-to-end example (xAI SDK, `AsyncClient` with `management_api_key`) creates a collection with `client.collections.create`, uploads PDFs with `upload_document`, polls `get_document` until `collections_pb2.DOCUMENT_STATUS_PROCESSED`, then enables `collections_search` and `code_execution` for a cross-document question; see the Source page for the full listing.
- With the OpenAI SDK, the collection must be pre-created and populated via the xAI console (console.x.ai) or the xAI SDK.
- Citations from this tool use `collections://collection_id/files/file_id` URIs identifying the file in the collection; external web sources keep `https://` URLs when web search or X search is combined.
- Collections search can be combined with `web_search()`, `x_search()` and `code_execution()`; Grok decides the search strategy (internal documents first, then external context, then synthesis).
- Usage is reported as `SERVER_SIDE_TOOL_COLLECTIONS_SEARCH` in `server_side_tool_usage`.
- Supports PDFs, text files, CSVs and other supported formats.
- Source: https://docs.grok.com/developers/tools/collections-search (retrieved 2026-12-07)

## Related

- [Citations](./citations.md)
- [Tool usage details](https://docs.grok.com/developers/tools/tool-usage-details)
- [Tool combinations](./tool-combinations.md)
