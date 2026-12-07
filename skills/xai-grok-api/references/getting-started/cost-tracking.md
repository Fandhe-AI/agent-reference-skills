---
source: https://docs.grok.com/developers/cost-tracking
---

# Cost tracking

Every inference response includes the exact per-request cost in `usage.cost_in_usd_ticks`.

## Signature / Usage

```text
cost_usd = cost_in_usd_ticks / 10,000,000,000
```

```python
import os
from xai_sdk import Client
from xai_sdk.chat import user

client = Client(api_key=os.getenv("XAI_API_KEY"))

chat = client.chat.create(
    model="grok-4.7",
    messages=[user("Say hello")],
)
response = chat.sample()

# Convenience property — ticks converted to dollars.
print(f"Cost: ${response.cost_usd:.6f}")

# Raw ticks for integer-precision accounting.
print(f"Cost (ticks): {response.usage.cost_in_usd_ticks}")
```

```json
"usage": {
    "input_tokens": 199,
    "output_tokens": 1,
    "total_tokens": 200,
    "cost_in_usd_ticks": 158500
}
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

completion = client.chat.completions.create(
    model="grok-4.7",
    messages=[{"role": "user", "content": "Say hello"}],
)

# cost_in_usd_ticks is available directly on the usage object.
cost_ticks = completion.usage.cost_in_usd_ticks
cost_usd = cost_ticks / 1e10
print(f"Cost: ${cost_usd:.6f}")
```

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Say hello"
  }' | jq '.usage.cost_in_usd_ticks'
```

Streaming with the OpenAI SDK (cost is only in the final chunk):

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

stream = client.chat.completions.create(
    model="grok-4.7",
    messages=[{"role": "user", "content": "Tell me a joke"}],
    stream=True,
    stream_options={"include_usage": True},
)

for chunk in stream:
    if chunk.usage:
        cost_ticks = chunk.usage.cost_in_usd_ticks
        print(f"\nCost: ${cost_ticks / 1e10:.6f}")
    elif chunk.choices:
        print(chunk.choices[0].delta.content or "", end="", flush=True)
```

Server-side tools (the cost covers all model decodes and every tool call in the agentic loop):

```python
import os
from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import web_search, x_search

client = Client(api_key=os.getenv("XAI_API_KEY"))

chat = client.chat.create(
    model="grok-4.7",
    tools=[web_search(), x_search()],
)
chat.append(user("What are people saying about SpaceXSI's latest announcement?"))

response = chat.sample()
print(response.content)

# Shows which server-side tools were invoked and how many times.
print(f"Tools used: {response.server_side_tool_usage}")
# Cost covers all model decodes + every tool call in the agentic loop.
print(f"Cost: ${response.cost_usd:.4f}")
```

Image and video generation:

```python
import os
from xai_sdk import Client

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Image generation
image = client.image.sample(
    model="grok-imagine-image-2.0",
    prompt="A cat on a rocket",
)
print(f"Image cost: ${image.cost_usd:.4f}")

# Video generation
video = client.video.generate(
    model="grok-imagine-video-1.5",
    prompt="A cat floating in space",
)
print(f"Video cost: ${video.cost_usd:.4f}")
```

## Notes

- The cost is per-request: each call returns what that individual request cost, whether it's a simple completion, a streaming response, or an agentic loop with server-side tools. This is the actual amount billed, after all applicable discounts (including prompt caching reductions) have been applied, and inclusive of all token costs and server-side tool invocation costs.
- The cost is expressed in **ticks**, where 1 USD = 10,000,000,000 ticks (10^10). For example, a response with `"cost_in_usd_ticks": 37756000` cost $0.0038. An image generation with `"cost_in_usd_ticks": 400000000` cost $0.04.
- Ticks exist for precision: they represent costs down to fractions of a cent without floating-point rounding.
- The xAI SDK provides a `cost_usd` convenience property that converts ticks to dollars automatically. The raw ticks are also accessible via `response.usage.cost_in_usd_ticks`.
- `cost_in_usd_ticks` is in the `usage` object of chat completions, Responses API, image generation, and video generation responses.
- The Vercel AI SDK (`@ai-sdk/xai`) does not currently surface `cost_in_usd_ticks` in its response metadata. To access it, use the OpenAI SDK or the raw REST API directly.
- Streaming: with the xAI SDK, each chunk carries a running `cost_in_usd_ticks` total; the last chunk reflects the final cost. With the OpenAI SDK or the REST API, set `stream_options: { include_usage: true }`; cost is only included in the final chunk (with empty `choices`).
- `cost_in_usd_ticks` is per-request; it does not accumulate across turns. In a multi-turn conversation, sum the costs yourself.
- Batch API: batch results include per-request costs. You can sum them to get the total batch cost, or read the `cost_breakdown` on the batch object itself (https://docs.grok.com/developers/advanced-api-usage/batch-api).
- Source: https://docs.grok.com/developers/cost-tracking (retrieved 2026-12-07)

## Related

- [Pricing](./pricing.md)
- [Rate limits](./rate-limits.md)
- [Release notes](./release-notes.md)
