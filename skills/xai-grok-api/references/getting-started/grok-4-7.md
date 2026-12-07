---
source: https://docs.grok.com/developers/grok-4-7
---

# Grok 4.7

Grok 4.7 is SpaceXSI's frontier model built for coding, agentic tasks, and knowledge work.

## Signature / Usage

```python
import os
from xai_sdk import Client
from xai_sdk.chat import user

client = Client(api_key=os.getenv("XAI_API_KEY"))

chat = client.chat.create(model="grok-4.7")
chat.append(user("Find and fix the bug, then explain it: function median(a){a.sort();return a[a.length/2]}"))

response = chat.sample()
print(response.content)
```

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env.XAI_API_KEY,
  baseURL: 'https://api.x.ai/v1',
});

const response = await client.responses.create({
  model: 'grok-4.7',
  input: [
    {
      role: 'user',
      content:
        'Find and fix the bug, then explain it: function median(a){a.sort();return a[a.length/2]}',
    },
  ],
});

console.log(response.output_text);
```

```bash
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-4.7",
    "input": "Find and fix the bug, then explain it: function median(a){a.sort();return a[a.length/2]}"
  }'
```

```javascript
import { xai } from '@ai-sdk/xai';
import { generateText } from 'ai';

const { text } = await generateText({
  model: xai('grok-4.7'),
  prompt:
    'Find and fix the bug, then explain it: function median(a){a.sort();return a[a.length/2]}',
});

console.log(text);
```

## Options / Props

| Property | Value |
| --- | --- |
| Model name | `grok-4.7` |
| Context window | 500,000 tokens |
| Knowledge cutoff | May 2026 |
| Modalities | Text and image input; text output |
| Output limit | No text output limit |
| Input price | $2.00 / 1M tokens |
| Output price | $6.00 / 1M tokens |
| Reasoning | Low, medium, high (default), or xhigh |
| APIs | Responses API (https://docs.grok.com/developers/rest-api-reference/inference/responses#create-new-response) |
| Tools | Function calling, web search, X search, code execution |

## Notes

- New to the Grok API? Follow the Quickstart (https://docs.grok.com/developers/quickstart) to create an account and make your first request.
- Rate limits and live pricing for your team are on the model detail page (https://docs.grok.com/developers/models/grok-4.7) and Pricing (https://docs.grok.com/developers/pricing).

### Important details

- **We highly recommend setting a `prompt_cache_key`** (Responses API; `x-grok-conv-id` header on Chat Completions). It routes a conversation's requests to the same server, making cache hits reliable; without it you often pay full input price on a cache-cold server. See Maximizing cache hits (https://docs.grok.com/developers/advanced-api-usage/prompt-caching/maximizing-cache-hits) and What Breaks Caching (https://docs.grok.com/developers/advanced-api-usage/prompt-caching/multi-turn) for common mistakes.
- **Long agent loops** additionally benefit from context compaction (https://docs.grok.com/developers/advanced-api-usage/context-compaction); for tool-heavy workloads see function calling (https://docs.grok.com/developers/tools/function-calling).
- **Encrypted reasoning is always returned on the Responses API.** `POST /v1/responses` responses from `grok-4.7` include `reasoning.encrypted_content` even when `include` does not list it, so multi-turn conversations keep the model's reasoning without extra configuration. Pass the reasoning items back unchanged in the next request's `input`; see Encrypted reasoning content (https://docs.grok.com/developers/model-capabilities/text/reasoning#encrypted-reasoning-content). Chat Completions is unchanged.

### Fast variant

Grok 4.7 Fast is the same model served on faster infrastructure. It costs 2x the standard token rates, or 1.5x for long-context requests. It's available only in Cursor and Grok Build (https://docs.grok.com/build/overview), and is billed through your plan there. It is not included in Grok Build's free tier. It is not available on the public Grok API. Rates are on the Pricing page (https://docs.grok.com/developers/pricing#grok-47-fast-pricing-cursor-and-grok-build-only).

### Where it runs

- **Grok API**: get a key from the console (https://console.x.ai/)
- **US regional endpoint**: also served at `https://us.api.x.ai/v1`, which keeps inference in the United States, with token usage priced at a 10% premium; see Regional Endpoints (https://docs.grok.com/developers/advanced-api-usage/regions)
- **Grok Build**: the default model of the coding agent (https://docs.grok.com/build/overview)
- **Cursor**: available on all plans
- **Model gateways**: OpenRouter, Vercel, and Cloudflare

### Learn more

- Reasoning (https://docs.grok.com/developers/model-capabilities/text/reasoning#the-reasoning_effort-parameter): controlling `reasoning_effort`, including `"xhigh"`
- Announcement (https://x.ai/news/grok-4-7): launch post with demos and full benchmark figures

- Source: https://docs.grok.com/developers/grok-4-7 (retrieved 2026-12-07)

## Related

- [Models](./models.md)
- [Pricing](./pricing.md)
- [Quickstart](./quickstart.md)
