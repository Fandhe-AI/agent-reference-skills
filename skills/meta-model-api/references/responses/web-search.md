---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/10_search_grounding.ipynb
---

# Web search

The built-in `web_search` tool runs searches server-side and returns `url_citation` annotations. Responses API only.

## Signature / Usage

```python
research = client.responses.create(
    model="muse-spark-1.3",
    input="Summarize the latest developments in nuclear fusion energy research.",
    tools=[{"type": "web_search"}],
)

# The model handles the whole search-and-synthesize flow; inspect the item types.
for item in research.output:
    print("output item:", item.type)

print()
print(research.output_text)
```

```python
for item in research.output:
    if item.type != "message":
        continue
    for block in item.content:
        if block.type != "output_text" or not block.annotations:
            continue
        print(f"{len(block.annotations)} citations\n")
        for ann in block.annotations:
            if ann.type == "url_citation":
                # Slice the exact passage this source backs.
                passage = block.text[ann.start_index : ann.end_index]
                print(f'  supports: "{passage}"')
                print(f"    {ann.title}")
                print(f"    {ann.url}\n")
```

The model decides whether to search, so check:

```python
searched = any(item.type == "web_search_call" for item in question.output)
citations = [
    ann
    for item in question.output
    if item.type == "message"
    for block in item.content
    if block.type == "output_text"
    for ann in (block.annotations or [])
    if ann.type == "url_citation"
]
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `tools=[{"type": "web_search"}]` | Enables search |
| `search_context_size` | Field on the tool, as in `tools=[{"type": "web_search", "search_context_size": "high"}]`: `"low"`, `"medium"`, `"high"`; more context costs latency and tokens |
| `web_search_call` | Output item for each search run |
| `url_citation` | `url`, `title`, `start_index`, `end_index` (character offsets into the block `text`) |

## Notes

- `output` interleaves `reasoning`, `web_search_call`, and `message` items. Filter by `item.type`, not by position.
- A `message` without `url_citation` annotations is a valid, ungrounded answer.
- When inserting footnote markers, work from the highest `end_index` down and number sources per unique URL.
- With streaming, read citations from `stream.get_final_response()`.
- Titles and URLs come from web pages. Treat them as untrusted when you render them.
- In the last example, `question` is another `client.responses.create()` response from the same notebook, not a string.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/10_search_grounding.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Responses streaming](./streaming.md)
- [Create and state](./create-and-state.md)
