---
source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching
---

# Prompt caching (overview)

The Grok API automatically caches matching starting messages of consecutive requests, giving faster time-to-first-token and lower cost for cached tokens.

## Signature / Usage

```bash
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "input": "What is prompt caching?",
    "prompt_cache_key": "b79ad29b-b3f9-463c-bca6-041d5058d366"
  }'
```

## Notes

- Caching is automatic. Setting `prompt_cache_key` (or the `x-grok-conv-id` HTTP header) is recommended to maximize the cache hit rate.
- The Responses API is recommended for Grok models and used in the examples: it carries the model's reasoning from one request to the next, either in the `reasoning` items you send back or through `previous_response_id`; Chat Completions has no field for encrypted reasoning. Prompt caching itself works the same way on both APIs.
- xAI prompt caching is automatic and keyed by `prompt_cache_key` / `x-grok-conv-id`; OpenAI and Anthropic features of the same name are covered by the openai-api-core and anthropic-api-core skills and are separate products with their own controls.
- Source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching (retrieved 2026-12-07)

## Related

- [How it works](./prompt-caching-how-it-works.md)
- [Maximizing cache hits](./prompt-caching-maximizing-cache-hits.md)
- [What breaks caching](./prompt-caching-what-breaks.md)
- [Usage and pricing](./prompt-caching-usage-and-pricing.md)
- [Best practices and FAQ](./prompt-caching-best-practices.md)
