---
source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/multi-turn
---

# What breaks prompt caching

A change to an earlier message breaks the cache from that message onward; to keep a whole conversation cached, only append new messages.

## Signature / Usage

Cache hit: append a new message and keep the prefix unchanged (Responses API, OpenAI SDK).

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_XAI_API_KEY",
    base_url="https://api.x.ai/v1",
)

conversation_id = "conv_abc123"
history = [
    {"role": "system", "content": "You are Grok, a helpful and truthful AI assistant built by SpaceXSI."},
    {"role": "user", "content": "What is prompt caching?"},
]

# Turn 1: Initial request (establishes the cache)
response = client.responses.create(
    model="grok-4.7",
    input=history,
    include=["reasoning.encrypted_content"],
    extra_body={"prompt_cache_key": conversation_id},
)
print(f"Turn 1 — Cached tokens: {response.usage.input_tokens_details.cached_tokens}")

history.extend(response.output)
history.append({"role": "user", "content": "Show me a code example."})

# Turn 2: Cache HIT — prefix is unchanged, only new items appended
response = client.responses.create(
    model="grok-4.7",
    input=history,
    include=["reasoning.encrypted_content"],
    extra_body={"prompt_cache_key": conversation_id},
)
print(f"Turn 2 — Cached tokens: {response.usage.input_tokens_details.cached_tokens}")
```

### Cache miss: editing an earlier message

Adapted (not in the official docs): the source marks the original assistant message (line 11) as deleted and the shortened one (line 12) as added; the request keeps only the edited message.

```bash
# The cache breaks at the edited assistant message
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "prompt_cache_key": "conv_abc123",
    "input": [
      {"role": "system", "content": "You are Grok, a helpful and truthful AI assistant built by SpaceXSI."},
      {"role": "user", "content": "What is prompt caching?"},
      {"role": "assistant", "content": "It stores KV pairs."},
      {"role": "user", "content": "Show me a code example."}
    ]
  }'
```

The assistant response was shortened to `"It stores KV pairs."`.

### Cache miss: removing a message

Adapted (not in the official docs): the source marks the assistant message (line 11) as deleted; the request leaves it out.

```bash
# The cache breaks where the assistant message was removed
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "prompt_cache_key": "conv_abc123",
    "input": [
      {"role": "system", "content": "You are Grok, a helpful and truthful AI assistant built by SpaceXSI."},
      {"role": "user", "content": "What is prompt caching?"},
      {"role": "user", "content": "Show me a code example."}
    ]
  }'
```

### Cache miss: reordering messages

```bash
# Cache MISS — user and system messages are swapped
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "prompt_cache_key": "conv_abc123",
    "input": [
      {"role": "user", "content": "What is prompt caching?"},
      {"role": "system", "content": "You are Grok, a helpful and truthful AI assistant built by SpaceXSI."},
      {"role": "assistant", "content": "Prompt caching stores KV pairs from unchanged prompt prefixes so they can be reused on subsequent requests. This makes responses faster and cheaper."},
      {"role": "user", "content": "Show me a code example."}
    ]
  }'
```

## Notes

- Never edit, remove, or reorder earlier messages; only append new ones. The same rules apply to the `messages` array of Chat Completions.
- For reasoning models, the reasoning of earlier turns is part of the cached prefix. On the Responses API, keep it in place either by sending back the reasoning items (append every item of each response's `output`, including `reasoning` items, unchanged, and set `include: ["reasoning.encrypted_content"]` on every request) or by using `previous_response_id`.
- When a follow-up request loses a turn's reasoning, the cache can match only up to that turn. See Troubleshooting reasoning.
- Adapted from the official docs: the official page shows the edit and removal examples with diff highlighting (deleted and added lines in one block); the examples above keep only the request that is actually sent. The reordering example is unchanged because its deleted and added lines are the same two lines swapped.
- Source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/multi-turn (retrieved 2026-12-07)

## Related

- [Troubleshooting reasoning](./troubleshooting-reasoning.md)
- [Usage and pricing](./prompt-caching-usage-and-pricing.md)
