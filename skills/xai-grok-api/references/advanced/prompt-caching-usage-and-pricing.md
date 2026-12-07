---
source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/usage-and-pricing
---

# Prompt caching usage and pricing

Read cached token counts from the response `usage` object; cached tokens are billed at a reduced price.

## Signature / Usage

Responses API: `usage.input_tokens_details.cached_tokens`

```json
{
  "usage": {
    "input_tokens": 125,
    "output_tokens": 48,
    "total_tokens": 173,
    "input_tokens_details": {
      "cached_tokens": 98
    },
    "output_tokens_details": {
      "reasoning_tokens": 0
    }
  }
}
```

Chat Completions API: `usage.prompt_tokens_details.cached_tokens`

```json
{
  "usage": {
    "prompt_tokens": 125,
    "completion_tokens": 48,
    "total_tokens": 173,
    "prompt_tokens_details": {
      "text_tokens": 125,
      "audio_tokens": 0,
      "image_tokens": 0,
      "cached_tokens": 98
    },
    "completion_tokens_details": {
      "reasoning_tokens": 0,
      "audio_tokens": 0,
      "accepted_prediction_tokens": 0,
      "rejected_prediction_tokens": 0
    }
  }
}
```

A typical multi-turn conversation:

```text
Turn 1: input_tokens=50,  cached_tokens=0    # First request, cache established
Turn 2: input_tokens=120, cached_tokens=50   # Previous 50 tokens cached
Turn 3: input_tokens=200, cached_tokens=120  # Previous 120 tokens cached
```

## Options / Props

### Verifying cache hits

| `cached_tokens` value | What it means |
|---|---|
| `0` | **Cache miss** — the entire prompt was computed from scratch. This is expected on the first request or after cache eviction. |
| `> 0` | **Cache hit** — some or all of your prompt prefix was served from cache. The number indicates how many tokens were reused. |
| Close to the input token count | **Near-full cache hit** — almost your entire prompt was served from cache, as when you resend the exact same request. |

### Billing

| Token type | Billing rate |
|---|---|
| Prompt tokens (non-cached) | Full prompt token price |
| Cached prompt tokens | Reduced cached prompt token price |
| Completion tokens | Full completion token price |
| Reasoning tokens | Full completion token price |

## Notes

- If `cached_tokens` is consistently 0 within a conversation, verify you set `prompt_cache_key` (or `x-grok-conv-id`) and are not modifying earlier messages.
- Long context pricing applies when total prompt tokens (including cached tokens) exceed the model's long context threshold; cached and non-cached tokens then use their respective long-context rates.
- Exact rates vary by model; see the Pricing page.
- Source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/usage-and-pricing (retrieved 2026-12-07)

## Related

- [Best practices and FAQ](./prompt-caching-best-practices.md)
