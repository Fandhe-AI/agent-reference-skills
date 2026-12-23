<!-- source: https://platform.claude.com/docs/en/build-with-claude/prompt-caching / last verified: 2026-12-23 -->

# Prompt caching

Cache prompt prefixes with `cache_control` to cut cost and latency, via automatic caching (one top-level breakpoint that auto-advances) or explicit breakpoints on individual content blocks (5-minute default TTL, optional 1-hour TTL).

## Signature / Usage

```python
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    cache_control={"type": "ephemeral"},
    system="You are an AI assistant tasked with analyzing literary works. Your goal is to provide insightful commentary on themes, characters, and writing style.",
    messages=[
        {
            "role": "user",
            "content": "Analyze the major themes in 'Pride and Prejudice'.",
        }
    ],
)
print(response.usage.model_dump_json())
```

1-hour cache:

```json
"cache_control": {"type": "ephemeral", "ttl": "1h"}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `cache_control` | `{"type": "ephemeral", "ttl"?: "5m" \| "1h"}` | Marks a breakpoint. Default TTL 5 minutes (refreshed free on each hit); `"1h"` costs 2x base input price for writes. |

Minimum cacheable prompt length by model: 512 tokens (Fable 5.2 / 5.1 / 5, Mythos 5.2 / 5.1 / 5, Opus 5.6 / 5.5 / 5, Sonnet 5.6 / 5.5, Haiku 5.5), 1,024 tokens (Opus 4.8, Opus 4.1, Sonnet 5, Sonnet 4.6), 2,048 tokens (Mythos Preview, Opus 4.7), 4,096 tokens (Opus 4.6, Opus 4.5, Haiku 4.5). Shorter prompts are processed without caching and return no error. Amazon Bedrock documents its own minimums.

Pricing multipliers: 5-min cache write 1.25x base input; 1-hour cache write 2x base input; cache read 0.1x base input, except 0.05x on Opus 5.6 / 5.5 and Sonnet 5.6 / 5.5, and 0.025x on Fable 5.2 / 5.1 and Mythos 5.2 / 5.1.

## Notes

- A cache entry becomes available only after the first response starts: for parallel requests, wait for the first response before sending the rest.
- Source: https://platform.claude.com/docs/en/build-with-claude/prompt-caching (retrieved 2026-12-23)
- Up to 4 cache breakpoints per request. Cache hierarchy: `tools` → `system` → `messages`. Cache writes happen only at the exact breakpoint; cache reads look backward up to 20 blocks per breakpoint.
- Cacheable: tool definitions, system content blocks, message text/image/document blocks, tool_use/tool_result blocks. Not cacheable: thinking blocks explicitly (though cached alongside other assistant-turn content), citation sub-blocks, empty text blocks.
- `usage.cache_creation_input_tokens` + `cache_read_input_tokens` + `input_tokens` = total input tokens.
- Invalidation: tool definition changes invalidate tools/system/messages caches; web search/citations/speed toggle invalidate only the tools cache; tool_choice invalidates tools+system; images invalidate tools+system; thinking parameter changes are model-specific and always invalidate the messages cache.
- Defining a tool in a `tool_addition` block under the `inline-tools-2026-09-15` beta header (mid-conversation system message) keeps the cache prefix: `tools` stays exactly as first sent, so only the appended message is processed as new input. The exception is a `tools` array with no non-deferred tool, where the first tool defined this way costs one full cache miss on that request.
- Pre-warm a cache with `max_tokens: 0` before real traffic arrives (response has empty `content` and `stop_reason: "max_tokens"`).
- Use [cache diagnostics](./cache-diagnostics.md) to identify exactly where a prompt prefix diverged instead of guessing.

## Related

- [cache-diagnostics.md](./cache-diagnostics.md)
- [context-editing.md](./context-editing.md)
- [compaction.md](./compaction.md)
