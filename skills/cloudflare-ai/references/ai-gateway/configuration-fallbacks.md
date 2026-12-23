---
source: https://developers.cloudflare.com/ai-gateway/configuration/fallbacks/
---

# Fallbacks

Specify model or provider fallbacks on the (deprecated) Universal endpoint to handle request failures. A fallback is triggered by a request error or a configured request timeout.

## Signature / Usage

`@cf/meta/llama-3.1-8b-instruct` was deprecated on 2026-05-30 and is not in the model catalog (see Notes).

```bash
curl https://gateway.ai.cloudflare.com/v1/{account_id}/{gateway_id} \
  --header 'Content-Type: application/json' \
  --data '[
  {
    "provider": "workers-ai",
    "endpoint": "@cf/meta/llama-3.1-8b-instruct",
    "headers": {
      "Authorization": "Bearer {cloudflare_token}",
      "Content-Type": "application/json"
    },
    "query": {
      "messages": [
        {
          "role": "system",
          "content": "You are a friendly assistant"
        },
        {
          "role": "user",
          "content": "What is Cloudflare?"
        }
      ]
    }
  },
  {
    "provider": "openai",
    "endpoint": "chat/completions",
    "headers": {
      "Authorization": "Bearer {open_ai_token}",
      "Content-Type": "application/json"
    },
    "query": {
      "model": "gpt-4o-mini",
      "stream": true,
      "messages": [
        {
          "role": "user",
          "content": "What is Cloudflare?"
        }
      ]
    }
  }
]'
```

## Options / Props

### Response header `cf-aig-step`

| Value | Meaning |
|-------|---------|
| `0` | Primary (first) model succeeded |
| `1` | Fell back to the second model |
| `2` | Fell back to the third model |
| n | Each further fallback increments by 1 |

## Notes

- By default a fallback fires when a model request returns an error. Add more fallbacks by appending objects to the array. Timeouts can also trigger fallback; see [configuration-request-handling.md](./configuration-request-handling.md).
- The Universal endpoint is deprecated; for new work use dynamic routes for fallbacks.
- Flow: AI Gateway tries Workers AI; on failure it proceeds to the OpenAI request.
- `@cf/meta/llama-3.1-8b-instruct` is kept as the official docs publish it, but it was deprecated on 2026-05-30 and is not in the model catalog (pin 41582ade); use a listed model instead. Of the replacements the announcement recommends, `@cf/zai-org/glm-4.7-flash` and `@cf/google/gemma-4-26b-a4b-it` are still listed. Those two return an OpenAI-style `choices` array; `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, also in the catalog, returns a `response` field like the retired model (response shapes: model schemas in the [catalog](https://developers.cloudflare.com/workers-ai/models/), pin 41582ade). Source: https://developers.cloudflare.com/changelog/post/2026-05-08-planned-model-deprecations/ (fetched 2026-12-24).

## Related

- [usage-universal-endpoint.md](./usage-universal-endpoint.md)
- [features-dynamic-routing.md](./features-dynamic-routing.md)
- [configuration-request-handling.md](./configuration-request-handling.md)
