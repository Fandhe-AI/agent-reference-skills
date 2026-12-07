---
source: https://docs.grok.com/developers/model-capabilities/text/reasoning
---

# Reasoning

Reasoning models think step-by-step before answering. This page covers the `reasoning_effort` parameter, the per-model behavior table, and summarized reasoning content.

## Signature / Usage

Set the effort with `reasoning={"effort": ...}` on the Responses API:

```python
response = client.responses.create(
    model="grok-4.7",
    reasoning={"effort": "high"},
    input=[
        {"role": "system", "content": "You are a highly intelligent AI assistant."},
        {"role": "user", "content": "Find all prime numbers p such that p^2 + 2 is also prime. Prove your answer."},
    ],
)
```

```python
chat = client.chat.create(
    model="grok-4.7",
    reasoning_effort="high",
    messages=[system("You are a highly intelligent AI assistant.")],
)
```

Stream the reasoning summary deltas:

```python
for event in stream:
    if event.type in ("response.reasoning_text.delta", "response.reasoning_summary_text.delta"):
        print(event.delta, end="", flush=True)
```

## Options / Props

### Effort levels

| Setting | Description | Best For |
|---|---|---|
| `"none"` | No reasoning. Available only on `grok-4.3` | Simple prompts where latency and cost matter most. |
| `"low"` | Uses some reasoning tokens, but still fast | Latency-sensitive agentic use and simple tool calling. |
| `"medium"` | More thinking for less-latency sensitive applications | Complex data analysis and long-context reasoning. |
| `"high"` | Uses more reasoning tokens for deeper thinking. Available on `grok-4.5` and later and on `grok-4.20-multi-agent` | Very challenging problems, complex math, multi-step logic, competition-level tasks |
| `"xhigh"` | Maximum reasoning depth, with correspondingly higher latency | The hardest problems, where answer quality matters more than response time |

### Summary table

| Model | `reasoning` parameter | Behavior |
|---|---|---|
| `grok-4.7` | `reasoning.effort`: `"low"` / `"medium"` / `"high"` (default) / `"xhigh"` | Controls reasoning depth (cannot be disabled) |
| `grok-4.6` | `reasoning.effort`: `"low"` / `"medium"` / `"high"` (default) / `"xhigh"` | Controls reasoning depth (cannot be disabled) |
| `grok-4.5` | `reasoning.effort`: `"low"` / `"medium"` / `"high"` (default) | Controls reasoning depth (cannot be disabled) |
| `grok-4.3` | `reasoning.effort`: `"none"` / `"low"` (default) / `"medium"` | Controls reasoning depth; `"none"` turns reasoning off |
| `grok-4.20-multi-agent` | `reasoning.effort`: `"low"` / `"medium"` / `"high"` / `"xhigh"` | Controls agent count (4 or 16) |

## Notes

- `grok-4.7`, `grok-4.6`, `grok-4.5`, and `grok-4.3` support `reasoning_effort`. Unspecified defaults to `"high"` on `grok-4.7`, `grok-4.6`, `grok-4.5`, and `"low"` on `grok-4.3`. Only `grok-4.3` accepts `"none"`; on other models a request with `"none"` returns a `400` error.
- `"xhigh"` is available on `grok-4.6` and later. On `grok-4.5`, requests with `"xhigh"` are treated as `"high"`.
- `presence_penalty` and `frequency_penalty` are not supported by current Grok models, and `stop` is not supported by reasoning models. On Chat Completions a request that sets one returns a `400` error; the Responses API accepts all three but ignores them.
- For `grok-4.20-multi-agent`, `reasoning.effort` controls how many agents collaborate, not depth (see Multi agent).
- Usage metrics expose `reasoning_tokens`; reasoning tokens are billed as part of total consumption.
- For `grok-4.7`, summarizations of the model's internal reasoning are exposed (Responses API events `response.reasoning_summary_text.delta`; xAI SDK `chunk.reasoning_content`; Vercel AI SDK `reasoning-delta` parts).
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source inconsistency: the May 15 retirement guide (https://docs.grok.com/developers/migration/may-15-retirement, retrieved 2026-12-07) says Grok 4.3 has "4 reasoning effort levels (none, low, medium, and high)" and suggests setting `high` explicitly, while this page lists `"none"` / `"low"` / `"medium"` for `grok-4.3` and says `"high"` is available on `grok-4.5` and later and on `grok-4.20-multi-agent`.
- Source: https://docs.grok.com/developers/model-capabilities/text/reasoning (retrieved 2026-12-07)

## Related

- [Encrypted reasoning content](./encrypted-reasoning.md)
- [Multi agent](./multi-agent.md)
- [Best practices](./best-practices.md)
