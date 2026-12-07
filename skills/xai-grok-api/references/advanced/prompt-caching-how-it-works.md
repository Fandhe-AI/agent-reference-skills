---
source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/how-it-works
---

# Prompt caching: how it works

The cache works from the start of the messages array; the leading messages that exactly match a previous request form the prefix served from cache.

## Signature / Usage

Request 1:

```text
[system] "You are a helpful assistant."
[user] "What is the capital of France?"
[assistant] "The capital of France is Paris."
```

Request 2:

```text
[system] "You are a helpful assistant."       ← cached
[user] "What is the capital of France?"       ← cached
[assistant] "The capital of France is Paris." ← cached
[user] "What about Germany?"                  ← new
```

## Notes

- First request: the full prompt is processed and cached. Subsequent requests: if the prefix matches, the cached portion is reused (a cache hit). Cached tokens are billed at a reduced rate.
- The first 3 messages above match Request 1 exactly, so they are served from cache; only the new message is computed.
- Prompt caching is not 100% guaranteed: entries can be evicted under memory pressure and requests may be routed to different servers. Set `prompt_cache_key` (or `x-grok-conv-id`) to maximize hit rates.
- xAI prompt caching is separate from the same-named OpenAI and Anthropic features (see the openai-api-core and anthropic-api-core skills).
- Source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/how-it-works (retrieved 2026-12-07)

## Related

- [Prompt caching](./prompt-caching.md)
- [Maximizing cache hits](./prompt-caching-maximizing-cache-hits.md)
