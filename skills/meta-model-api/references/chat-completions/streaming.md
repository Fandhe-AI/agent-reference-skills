---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/02_streaming.ipynb
---

# Streaming

`stream=True` returns server-sent event chunks; text arrives in `chunk.choices[0].delta.content`.

## Signature / Usage

```python
stream = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {"role": "user", "content": "List three uses for a hash map, one line each."}
    ],
    stream=True,
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
```

Ask for token usage:

```python
stream = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {"role": "user", "content": "Give me a one-sentence tip for code review."}
    ],
    stream=True,
    stream_options={"include_usage": True},
)

text = ""
usage = None
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        text += chunk.choices[0].delta.content
    if chunk.usage:
        usage = chunk.usage

print(text)
print("usage:", usage)
```

Keep partial text when the stream drops:

```python
def stream_completion(messages, **kwargs):
    """Stream a completion, render deltas live, and return the full text."""
    parts = []
    try:
        stream = client.chat.completions.create(
            model="muse-spark-1.3", messages=messages, stream=True, **kwargs
        )
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                piece = chunk.choices[0].delta.content
                parts.append(piece)
                print(piece, end="", flush=True)
    except (APITimeoutError, APIConnectionError) as exc:
        print(f"\n[stream interrupted: {type(exc).__name__}; keeping partial text]")
    print()
    return "".join(parts)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `stream` | `True` to receive chunks |
| `stream_options` | `{"include_usage": True}` adds `usage`; read it from whichever chunk has it |
| `delta.content` | Can be `None`, for example on the final chunk |
| `finish_reason` | Set on the final chunk |

## Notes

- Guard every chunk: `choices` can be empty (usage-only chunk) and `delta.content` can be `None`.
- A retry restarts the stream from the beginning. Set a timeout and catch `APITimeoutError` and `APIConnectionError`.
- Deltas carry the answer text, not the reasoning, so a reasoning-heavy prompt can pause before content streams.
- `APITimeoutError` and `APIConnectionError` are imported with `from openai import APIConnectionError, APITimeoutError`.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/02_streaming.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Responses streaming](../responses/streaming.md)
- [Errors and retry](../getting-started/errors-and-retry.md)
