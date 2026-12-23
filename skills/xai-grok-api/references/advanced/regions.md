---
source: https://docs.grok.com/developers/advanced-api-usage/regions
---

# Regional endpoints

Use `https://us.api.x.ai/v1` for US-based request handling and inference; `https://api.x.ai` is the global endpoint and processing location is not guaranteed there.

## Signature / Usage

```bash
curl https://us.api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Explain latency versus throughput in two sentences."
  }'
```

### xAI SDK

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user

client = Client(
    api_key=os.getenv("XAI_API_KEY"),
    api_host="us.api.x.ai",
)

chat = client.chat.create(model="grok-4.7")
chat.append(user("Explain latency versus throughput in two sentences."))

print(chat.sample().content)
```

### OpenAI SDK (Python)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://us.api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="Explain latency versus throughput in two sentences.",
)

print(response.output_text)
```

### Model not on the US endpoint (`404`)

```json
{
  "code": "not-found",
  "error": "The model grok-4-1-fast-reasoning does not exist or your team <team_id> does not have access to it. If you believe this is a mistake, please contact support and quote your team ID and the model name."
}
```

## Notes

- As of 2026-12-23 the examples on the official page use `api.grok.com` and `us.api.grok.com`. This skill keeps `api.x.ai`: no official announcement of a host change, switch date or status of the old host was found in the release notes. Source: https://docs.grok.com/developers/advanced-api-usage/regions.md
- Available to every team; existing API keys work on both endpoints. The Python SDK (`xai_sdk`) takes the bare host `us.api.x.ai`.
- The US endpoint currently serves `grok-4.7` and `grok-4.6` only, and no image generation or video generation APIs. `GET https://us.api.x.ai/v1/models` and the console models page show the current list. Requesting another model, including `grok-latest`, fails with `404 Not Found`; if a globally available model returns this, confirm the client calls the intended endpoint first.
- Pricing: token usage costs 10% more than on the global endpoint, applying to input, output and cached input tokens, including long-context rates; prompt caching discounts still apply.
- The US guarantee covers: handling of the request by API servers, inference, safety moderation of request and response, and storage of retained request metadata, prompt inputs and model outputs.
- Files, Collections, and server-side tools (web search, X search, code execution) still work on the US endpoint but are outside the US guarantee and may process data outside the United States. The guarantee also excludes the network path between your systems and the endpoint.
- A regional endpoint is not by itself a comprehensive data-residency guarantee; contact sales@x.ai for contractual requirements.
- FAQ: the US endpoint accepts the same parameters as global (function calling, server-side tools, files, structured outputs). Prompt cache hits are not guaranteed across endpoints; keep each conversation on one endpoint and set a `prompt_cache_key`. Zero Data Retention is team-level and applies regardless of endpoint.
- Vercel AI SDK: the official page uses `createXai({ apiKey: process.env.XAI_API_KEY, baseURL: 'https://us.api.x.ai/v1' })` from `@ai-sdk/xai`.
- Source: https://docs.grok.com/developers/advanced-api-usage/regions (retrieved 2026-12-07)

## Related

- [mTLS authentication](./mtls.md)
- [Maximizing cache hits](./prompt-caching-maximizing-cache-hits.md)
