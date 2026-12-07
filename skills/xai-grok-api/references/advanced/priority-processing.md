---
source: https://docs.grok.com/developers/advanced-api-usage/priority-processing
---

# Priority processing

Add `service_tier: "priority"` to a request body to get higher scheduling priority (lower TTFT and inter-token latency) at a premium token price.

## Signature / Usage

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Explain the Riemann hypothesis in one paragraph.",
    "service_tier": "priority"
  }'
```

### xAI SDK

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user

client = Client(api_key=os.getenv("XAI_API_KEY"))

chat = client.chat.create(
    model="grok-4.7",
    service_tier="priority",
)
chat.append(user("Explain the Riemann hypothesis in one paragraph."))

response = chat.sample()

print(response.content)
print(f"Tier used: {response.service_tier}")
```

### Response

```json
{
  "id": "resp_abc123",
  "model": "grok-4.7",
  "service_tier": "priority",
  "usage": {
    "input_tokens": 42,
    "output_tokens": 156,
    "cost_in_usd_ticks": 37756000
  }
}
```

## Options / Props

| Value | Meaning |
|-------|---------|
| `"default"` | Standard processing. This is the same as omitting the field entirely. |
| `"priority"` | Request higher scheduling priority at a premium token price. |

## Notes

- No capacity reservations or advance provisioning required. Supported on Chat Completions and Responses.
- The response always includes a `service_tier` field showing the tier actually used. You are only billed at the priority rate when the response confirms `"priority"`; `"default"` means it was served at the default tier.
- Cache discounts still apply to cached input tokens before the priority multiplier. See the Pricing page for per-model rates.
- Best practices: use it for latency-sensitive, user-facing paths (use the Batch API for background jobs); log the returned `service_tier`; combine with prompt caching.
- Source: https://docs.grok.com/developers/advanced-api-usage/priority-processing (retrieved 2026-12-07)

## Related

- [Batch API](./batch-api.md)
- [Prompt caching](./prompt-caching.md)
