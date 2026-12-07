---
source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/maximizing-cache-hits
---

# Maximizing cache hits (`prompt_cache_key`, `x-grok-conv-id`)

Route requests of one conversation to the same server by setting `prompt_cache_key` in the body or the `x-grok-conv-id` header.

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

### `x-grok-conv-id` header (Chat Completions)

```bash
curl https://api.x.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "x-grok-conv-id: conv_abc123" \
  -d '{
    "model": "grok-4.7",
    "messages": [
      {"role": "system", "content": "You are Grok, a helpful and truthful AI assistant built by SpaceXSI."},
      {"role": "user", "content": "What is prompt caching?"}
    ]
  }'
```

### gRPC metadata (xAI SDK)

```python
from xai_sdk import Client
from xai_sdk.chat import system, user

client = Client(
    api_key="YOUR_API_KEY",
    metadata=(("x-grok-conv-id", "conv_abc123"),),
)

chat = client.chat.create(model="grok-4.7")
chat.append(system("You are Grok, a helpful and truthful AI assistant built by SpaceXSI."))
chat.append(user("What is prompt caching?"))

response = chat.sample()
print(f"Response: {response.content}")
print(f"Cached tokens: {response.usage.cached_prompt_text_tokens}")
```

### OpenAI SDK (Python)

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_XAI_API_KEY",
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="What is prompt caching?",
    extra_body={
        "prompt_cache_key": "b79ad29b-b3f9-463c-bca6-041d5058d366",
    },
)

print(response.output_text)
print(f"Cached tokens: {response.usage.input_tokens_details.cached_tokens}")
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `prompt_cache_key` | string (body field) | Routes requests with the same key to the same server; cache entries are stored per-server. |
| `x-grok-conv-id` | HTTP header / gRPC metadata | Functions identically to `prompt_cache_key`. Accepted by both Responses and Chat Completions; when both are set, `prompt_cache_key` takes priority. |

## Notes

- Vercel AI SDK: the official page shows `providerOptions: { xai: { promptCacheKey: '...' } }` in `generateText` (`@ai-sdk/xai`).
- For the gRPC API via the xAI SDK, pass `x-grok-conv-id` as gRPC metadata to enable sticky routing.
- xAI-specific parameter names; not the same as OpenAI's `prompt_cache_key` semantics documented in the openai-api-core skill or Anthropic's `cache_control` (anthropic-api-core).
- Source: https://docs.grok.com/developers/advanced-api-usage/prompt-caching/maximizing-cache-hits (retrieved 2026-12-07)

## Related

- [What breaks caching](./prompt-caching-what-breaks.md)
- [Best practices and FAQ](./prompt-caching-best-practices.md)
