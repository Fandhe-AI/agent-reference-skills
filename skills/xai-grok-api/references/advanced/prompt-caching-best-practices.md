---
source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/best-practices
---

# Prompt caching best practices and FAQ

Checklist for maximizing cache hits, supported models, and common questions.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/advanced-api-usage/prompt-caching/how-it-works

```text
[system] "You are a helpful assistant."       ← cached
[user] "What is the capital of France?"       ← cached
[assistant] "The capital of France is Paris." ← cached
[user] "What about Germany?"                  ← new
```

### Best practices

1. Always set `prompt_cache_key` (or the `x-grok-conv-id` header) — routes requests to the same server.
2. Use a stable conversation ID — a UUID or your application's session ID works well.
3. Never modify earlier messages — only append new ones. Any edit, removal, or reorder breaks the cache from that point onward.
4. Front-load static content — system prompts, few-shot examples, and reference documents go at the beginning.
5. Monitor `cached_tokens` — if consistently 0, verify your conversation ID and message ordering.
6. Handle cache misses gracefully — eviction and routing mean hits aren't guaranteed; your application should work without caching.

### FAQ

- **Does caching affect output quality?** No. Caching only accelerates prompt processing; output is identical.
- **How long do cache entries persist?** They can be evicted at any time due to server load or restarts. Set `prompt_cache_key` (or `x-grok-conv-id`) to maximize retention by routing to the same server.
- **Can I force a cache miss?** Not reliably. A different or missing `prompt_cache_key` / `x-grok-conv-id` can route to a server with no cache for your prompt, but can also reach one that has it. To keep a prompt from matching earlier requests, change the start of the prompt (`instructions` if set, otherwise the first message), since matching begins there.
- **Does caching work with streaming?** Yes, streaming and non-streaming.
- **Does caching work with tool calls and function calling?** Yes. The cacheable prefix includes all messages up to and including tool call results, as long as the prefix is unchanged.

## Notes

- Prompt caching is available on all `grok` language models. Check the Pricing page for which models support caching and their cached token pricing.
- xAI prompt caching is a separate product from OpenAI / Anthropic prompt caching (see the openai-api-core and anthropic-api-core skills).
- Source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/best-practices (retrieved 2026-12-07)

## Related

- [Prompt caching](./prompt-caching.md)
- [Maximizing cache hits](./prompt-caching-maximizing-cache-hits.md)
