---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/01_chat_completions.ipynb
---

# OpenAI compatibility

Where Model API differs from OpenAI Chat Completions, as far as the recipes state it.

## Signature / Usage

An unsupported value returns `HTTP 400`:

```python
try:
    # n must be 1; this is a malformed request
    client.chat.completions.create(
        model="muse-spark-1.3",
        messages=[{"role": "user", "content": "hi"}],
        n=2,
    )
except BadRequestError as exc:
    body = exc.body or {}
    print("status_code:", exc.status_code)
    print("type:", body.get("type"))
    print("param:", body.get("param"))
    print("message:", body.get("message"))
```

A `developer` message is the preferred way to set standing rules:

```python
response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[
        {
            "role": "developer",
            "content": "You are a terse assistant. Answer in exactly one sentence, with no preamble.",
        },
        {"role": "user", "content": "Why do reasoning models use chain-of-thought?"},
    ],
)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Parameter | Behavior on `muse-spark-1.3` |
| --- | --- |
| `stop`, `logit_bias`, `verbosity` | Not supported; `HTTP 400` |
| `n` | Must be 1; `n > 1` returns `HTTP 400` |
| `logprobs` | Not supported without `reasoning_effort="none"` |
| `tool_choice` | Only `"auto"` (default); `"none"`, `"required"`, and named function choices return `HTTP 400` |
| `system` role | Accepted, applied at the `developer` level |
| `temperature` | 0 to 2, default `1.0`; set `temperature` or `top_p`, not both |

## Notes

- The sources say "a few others" are unsupported too, without listing them all. Treat the table as incomplete.
- The `logprobs` exception depends on `reasoning_effort="none"`, which the reasoning recipe says is not reliably available yet on the public endpoint.
- `developer` is the highest-precedence role you can set and overrides conflicting `user` instructions. Prefer it over `system`.
- `web_search` is a Responses API built-in tool; Chat Completions accepts only `function` tools.
- `client` is set up as in [Client setup](./client-setup.md), and `BadRequestError` is imported from `openai`.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/01_chat_completions.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/03_tool_calling.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/09_error_handling.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Errors and retry](./errors-and-retry.md)
- [Tool calling](../chat-completions/tool-calling.md)
- [Reasoning effort](../chat-completions/reasoning-effort.md)
