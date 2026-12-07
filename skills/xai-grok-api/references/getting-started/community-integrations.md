---
source: https://docs.grok.com/developers/community
---

# Community integrations

Grok is also accessible via community integrations: LiteLLM and the Vercel AI SDK.

## Signature / Usage

```python
from litellm import completion
import os

os.environ['XAI_API_KEY'] = ""
response = completion(
    model="xai/grok-4.7",
    messages=[
        {
            "role": "user",
            "content": "What's the weather like in Boston today in Fahrenheit?",
        }
    ],
    max_tokens=10,
    response_format={ "type": "json_object" },
    seed=123,
    temperature=0.2,
    top_p=0.9,
    user="user",
)
print(response)
```

```javascript
import { xai } from '@ai-sdk/xai';
import { generateText } from 'ai';

const { text } = await generateText({
    model: xai('grok-4.7'),
    prompt: 'Write a vegetarian lasagna recipe for 4 people.',
});
```

```javascript
import { createXai } from '@ai-sdk/xai';

const xai = createXai({
    apiKey: 'your-api-key',
});
```

```javascript
import { xai } from '@ai-sdk/xai';
import { generateImage } from 'ai';

const { image } = await generateImage({
    model: xai.image('grok-imagine-image-2.0'),
    prompt: 'A cat in a tree',
});
```

## Notes

- LiteLLM provides a simple SDK or proxy server for calling different LLM providers. To use SpaceXSI as your provider, swap out the model name and API key to SpaceXSI's Grok model in your configuration. Latest information: LiteLLM xAI Provider Documentation (https://docs.litellm.ai/docs/providers/xai).
- Vercel's AI SDK (https://sdk.vercel.ai/) supports an xAI Grok Provider (https://sdk.vercel.ai/providers/ai-sdk-providers/xai). By default it uses your Grok API key in the `XAI_API_KEY` variable. The Vercel AI SDK itself is covered by the vercel-ai-sdk skill.
- Cloud-hosted variants are covered in separate pages: Google Cloud Vertex AI and Microsoft Foundry.
- Source: https://docs.grok.com/developers/community (retrieved 2026-12-07)

## Related

- [Google Cloud Vertex AI](./google-cloud-vertex-ai.md)
- [Microsoft Foundry](./microsoft-foundry.md)
- [Docs MCP server](./docs-mcp.md)
