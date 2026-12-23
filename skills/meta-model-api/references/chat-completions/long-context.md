---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/08_long_context.ipynb
---

# Long context

Input and requested output share a 1,048,576-token window; there is no server-side truncation.

## Signature / Usage

```python
WINDOW = 1_048_576


def count_input_tokens(text):
    result = client.post(
        "/responses/input_tokens",
        body={"model": "muse-spark-1.3", "input": text},
        cast_to=object,
    )
    return result["input_tokens"]
```

A sliding window keeps instruction messages and recent turns:

```python
def trim_history(messages, max_messages=8):
    """Keep instruction messages, drop the oldest turns beyond the window."""
    instructions = [m for m in messages if m["role"] in ("developer", "system")]
    turns = [m for m in messages if m["role"] not in ("developer", "system")]
    keep = max(0, max_messages - len(instructions))
    return instructions + turns[-keep:]
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Item | Description |
| --- | --- |
| Window | 1,048,576 tokens, shared by input and output |
| `POST /v1/responses/input_tokens` | Returns the exact input token count without generating |
| Over budget | `HTTP 400` |
| `truncation: "auto"` | Rejected |

## Notes

- In `trim_history`, when the number of instruction messages is `max_messages` or more, `keep` becomes 0 and `turns[-0:]` returns every turn, so nothing is trimmed. Handle `keep == 0` separately if that can happen.
- Trimming forgets old turns. Summarize them instead when their content still matters.
- Use full text when exact wording matters (code, contracts) and summaries when the gist is enough.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/08_long_context.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Input tokens](../responses/input-tokens.md)
- [Prompt caching](./prompt-caching.md)
