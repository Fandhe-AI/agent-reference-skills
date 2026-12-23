---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/01_chat_completions.ipynb
---

# Chat completion

`POST /v1/chat/completions` through the OpenAI SDK; stateless, so send the whole conversation on every request.

## Signature / Usage

```python
response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {"role": "user", "content": "In two sentences, what is the Meta Model API?"},
    ],
)

print(response.choices[0].message.content)
print()
print("finish_reason:", response.choices[0].finish_reason)
print("usage:", response.usage)
```

Multi-turn: append the assistant reply and the next user message.

```python
opinion = client.chat.completions.create(model="muse-spark-1.3", messages=messages)
messages.append({"role": "assistant", "content": opinion.choices[0].message.content})

# Turn 2, with history: now "your previous answer" has a referent
messages.append(
    {
        "role": "user",
        "content": "Expand your previous answer into a short paragraph with an example.",
    }
)
expanded = client.chat.completions.create(model="muse-spark-1.3", messages=messages)
print("Turn 2 (with history):", expanded.choices[0].message.content)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `model` | `muse-spark-1.3` |
| `messages` | Array of `{role, content}`; roles shown: `developer`, `system`, `user`, `assistant`, `tool` |
| `temperature` | 0 to 2, default `1.0`; leave unset for most workloads |
| `top_p` | Alternative to `temperature`; do not set both |
| `finish_reason` | `stop`, `length` (token cap), or `tool_calls` |
| `usage` | `prompt_tokens`, `completion_tokens`, `total_tokens` |

## Notes

- Muse Spark reasons before answering. Reasoning tokens appear in `usage` and count as output tokens, so a one-word reply can report dozens of completion tokens.
- The server keeps no memory between calls. For server-side state use the Responses API with `previous_response_id`.
- In the multi-turn example, `messages` is a list the notebook defines just before this excerpt, holding the first user message.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/01_chat_completions.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Streaming](./streaming.md)
- [OpenAI compatibility](../getting-started/openai-compatibility.md)
- [Create and state](../responses/create-and-state.md)
