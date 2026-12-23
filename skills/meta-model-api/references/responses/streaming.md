---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/10_search_grounding.ipynb
---

# Responses streaming

Stream a response with the SDK helper or with `stream=True`.

## Signature / Usage

```python
with client.responses.stream(
    model="muse-spark-1.3",
    input="What are the latest developments in AI regulation?",
    tools=[{"type": "web_search"}],
) as stream:
    for event in stream:
        if event.type == "response.output_text.delta":
            print(event.delta, end="", flush=True)
    print()
    final = stream.get_final_response()
```

With `stream=True`, `create()` returns the events directly; `response.completed` carries the usage:

```python
    stream = client.responses.create(
        model=MODEL,
        stream=True,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_image",
                        "image_url": image_data_uri,
                    },
                    {
                        "type": "input_text",
                        "text": prompt,
                    },
                ],
            },
        ],
    )

    html_chunks = []
    tokens = 0
    for event in stream:
        if event.type == "response.output_text.delta":
            html_chunks.append(event.delta)
            print(".", end="", flush=True)
        elif event.type == "response.completed":
            if event.response.usage:
                tokens = event.response.usage.total_tokens
    print()
```

An event adapter from the SAM recipe:

```python
async def stream_events(stream: AsyncIterable[Any]) -> AsyncIterator[ResponsesEventLike]:
    """Convert the SDK's typed events to the plain Responses-event dicts the parser
    consumes, and finalize each output-text lane. The API streams
    `response.content_part.done` but not `response.output_text.done`, which the
    parser uses to close a lane, so synthesize it from the content part."""
    completed_lanes: set[tuple[object, object, object]] = set()
    async for event in stream:
        data = event.model_dump() if hasattr(event, "model_dump") else dict(event)
        lane = (
            data.get("item_id"),
            data.get("output_index"),
            data.get("content_index"),
        )
        if data.get("type") == "response.output_text.done":
            if lane not in completed_lanes:
                completed_lanes.add(lane)
                yield data
            continue
        yield data
        part = data.get("part")
        if (
            data.get("type") == "response.content_part.done"
            and lane not in completed_lanes
            and isinstance(part, dict)
            and part.get("type") == "output_text"
            and isinstance(part.get("text"), str)
        ):
            completed_lanes.add(lane)
            yield {
                "type": "response.output_text.done",
                "item_id": data.get("item_id"),
                "output_index": data.get("output_index"),
                "content_index": data.get("content_index"),
                "text": part["text"],
            }
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Event type | Use in the source |
| --- | --- |
| `response.output_text.delta` | Text increment in `event.delta` |
| `response.output_text.done` | Closes a text lane; the SAM recipe synthesizes it when absent |
| `response.content_part.done` | Carries the finished part in `part` |
| `response.completed` | Terminal event with `event.response.usage` |

## Notes

- The SDK helper `client.responses.stream()` gives the complete response from `stream.get_final_response()`.
- The docstring in `sam_api.py` says the API streams `response.content_part.done` but not `response.output_text.done`. That statement is about the SAM stream it consumes; do not assume it for every model.
- `ResponsesEventLike` comes from `meta_sam_parser`, a package under the SAM License rather than MIT. Its API is not covered here.
- The full list of event types is not given by the sources. `response.completed` is used in [Ground pixels in a photo](../../samples/ground-pixels-in-photo.md).
- `client`, `MODEL`, `SYSTEM_PROMPT`, `image_data_uri`, `prompt`, and the typing imports are outside the excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/10_search_grounding.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/07_sam/01_api_basics/python/sam_api.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/10_perception_grounding/perception_grounding.py (commit a734562; retrieved 2026-12-23)

## Related

- [Chat streaming](../chat-completions/streaming.md)
- [Web search](./web-search.md)
