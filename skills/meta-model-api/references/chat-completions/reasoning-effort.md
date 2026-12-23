---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/06_reasoning_tokens.ipynb
---

# Reasoning effort (Chat Completions)

`reasoning_effort` sets how much the model reasons before answering.

## Signature / Usage

```python
for effort in ("minimal", "low", "medium", "high"):
    response = client.chat.completions.create(
        model="muse-spark-1.3",
        messages=[{"role": "user", "content": question}],
        reasoning_effort=effort,
    )
    reasoning_tokens = response.usage.completion_tokens_details.reasoning_tokens
    answer = response.choices[0].message.content.strip()
    print(f"{effort:>8}: {reasoning_tokens:>4} reasoning tokens -> {answer[:20]}")
```

```python
response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Name a prime number between 10 and 20."}],
    reasoning_effort="low",
)
message = response.choices[0].message
print("answer:", message.content)
print("reasoning_content:", (message.model_extra or {}).get("reasoning_content"))
print("reasoning_tokens:", response.usage.completion_tokens_details.reasoning_tokens)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Value | Description |
| --- | --- |
| `none` | Switches reasoning off; a string, not Python `None`. Not reliably available yet on the public endpoint |
| `minimal` | Fewest reasoning tokens |
| `low`, `medium`, `high` | Increasing depth |
| `xhigh` | Accepted; same reasoning strength as `high` |

## Notes

- The default when `reasoning_effort` is omitted is still being finalized according to the recipe.
- `reasoning_tokens` are part of `completion_tokens` and are billed as output (`usage.completion_tokens_details.reasoning_tokens`).
- `reasoning_content`: the recipe says the field is empty today on the public endpoint, so do not depend on reading it. The API fundamentals README describes recipe 06 as reading `reasoning_content`. Both are recorded as written.
- These values are for Chat Completions. The Responses API examples use `reasoning.effort`; see [Create and state](../responses/create-and-state.md).
- The sources differ by endpoint: `metacua`'s `llm.py`, which targets the Responses API, names `low`, `medium`, and `high` as the accepted values and changes `minimal` to `low`. The `minimal` value here comes from the Chat Completions recipe.
- `question` in the loop is a prompt string defined in the same notebook cell, outside the excerpt.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/06_reasoning_tokens.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/13_macos_cua/python/metacua/llm.py (commit a734562; retrieved 2026-12-23)

## Related

- [Reasoning replay](../responses/reasoning-replay.md)
- [Chat completion](./create.md)
