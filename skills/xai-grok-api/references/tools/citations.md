---
source: https://docs.grok.com/developers/tools/citations
---

# Citations

Agentic tool responses carry two kinds of citation data: all citations (every source encountered) and inline citations (markdown links in the response text with structured annotations).

## Signature / Usage

```python
response.citations
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input=[
        {"role": "user", "content": "What is xAI?"}
    ],
    tools=[
        {"type": "web_search"},
    ],
    include=["no_inline_citations"],  # Disable inline citations
)
```

Reading annotations:

```python
# Access annotations from the response
for item in response.output:
    if item.type == "message":
        for content in item.content:
            if content.type == "output_text":
                for annotation in content.annotations:
                    print(f"Citation [{annotation.title}]:")
                    print(f"  URL: {annotation.url}")
                    print(f"  Position: {annotation.start_index} to {annotation.end_index}")
```

xAI SDK:

```python
content = response.content

for citation in response.inline_citations:
    # Extract the markdown link from the response text
    citation_text = content[citation.start_index:citation.end_index]
    print(f"Citation text: {citation_text}")
```

## Options / Props

### Inline citation configuration

| | Responses API (cURL, Python/JS OpenAI SDK, JS AI SDK) | xAI Python SDK |
| --- | --- | --- |
| **Default** | Enabled; response text may include `[[N]](https://docs.grok.com/developers)` links without extra configuration | Disabled; omit `include`, or do not pass `"inline_citations"` |
| **Enable** | Enabled by default, no additional action needed. | Pass `include=["inline_citations"]` to the `chat.create()` method |
| **Disable** | Pass `include=["no_inline_citations"]` | Disabled by default |

### Annotation fields

| Field | Type | Description |
| --- | --- | --- |
| `type` | string | Always `"url_citation"` |
| `url` | string | The source URL |
| `start_index` | int | Character position where the citation starts in the response text |
| `end_index` | int | Character position where the citation ends (exclusive) |
| `title` | string | The citation label; for text citations, this is the visible citation number (e.g., "1", "2") |

## Notes

- `response.citations` is always returned by default and lists URLs for all sources the agent encountered; not every URL is necessarily referenced in the final answer.
- Inline citation format is `[[N]](https://docs.grok.com/developers)`; `N` starts from 1 and increments, and a repeated source reuses its original number. Enabling inline citations does not guarantee the model cites on every answer.
- With inline citations disabled, the response text has no `[[N]](https://docs.grok.com/developers)` links; `annotations` on `output_text` blocks may still be present but only list sources encountered, without positional references.
- When `enable_image_search` is on for `web_search`, Grok may embed images as `![alt](https://docs.grok.com/developers)` instead of numbered citations; image embeds can also produce annotation metadata, and the annotation `title` is not shown in the Markdown image.
- `start_index` / `end_index` follow Python slice convention: `start_index` is the first `[`, `end_index` is immediately after the closing `)` (exclusive).
- Streaming: markdown links appear in `chunk.content` in real time; in the xAI SDK `chunk.inline_citations` is available per chunk and `response.inline_citations` accumulates on the final response. Each xAI SDK citation has `id`, `start_index`, `end_index`, and `web_citation` or `x_citation` (check with `HasField`) carrying `url`.
- Collections search citations use `collections://collection_id/files/file_id` URIs.
- Source: https://docs.grok.com/developers/tools/citations (retrieved 2026-12-07)

## Related

- [Web search](https://docs.grok.com/developers/tools/web-search)
- [Collections search](./collections-search.md)
- [Streaming and sync](./streaming-and-sync.md)
