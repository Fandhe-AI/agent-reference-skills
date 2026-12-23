---
source: https://docs.grok.com/developers/quickstart
---

# Quickstart

Five steps from account creation to a first Grok API request and image generation.

## Signature / Usage

### Step 1: Create a SpaceXSI account

Sign up for an account at https://console.x.ai/login?mode=sign-up, then load it with credits to start using the API.

### Step 2: Generate an API key

Create an API key via the API Keys page (https://console.x.ai/team/default/api-keys), then export it or add it as an environment variable.

```bash
export XAI_API_KEY="your_api_key"
```

Or add it to a `.env` file in your project directory:

```bash
XAI_API_KEY=your_api_key
```

### Step 3: Install an SDK

```bash
npm install ai @ai-sdk/xai zod
```

```bash
pip install openai
```

```bash
npm install openai
```

```bash
pip install xai-sdk
```

The four commands above are for the Vercel AI SDK (JavaScript), the OpenAI SDK (Python), the OpenAI SDK (JavaScript) and the xAI SDK (Python), in that order.

### Step 4: Make your first request

Send a coding prompt to Grok Build (`grok-4.7`) and get a response. The same model powers agentic coding in Grok Build and is available on the Grok API.

```python
from openai import OpenAI

client = OpenAI(
    api_key="<YOUR_XAI_API_KEY_HERE>",
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}",
)

print(response.output_text)
```

```python
import os
from xai_sdk import Client
from xai_sdk.chat import user

client = Client(api_key=os.getenv("XAI_API_KEY"))

chat = client.chat.create(model="grok-4.7")
chat.append(user("Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"))

print(chat.sample().content)
```

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"
  }'
```

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: process.env.XAI_API_KEY,
  baseURL: 'https://api.x.ai/v1',
});

const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}',
});

console.log(response.output_text);
```

```javascript
import { xai } from '@ai-sdk/xai';
import { generateText } from 'ai';

const { text } = await generateText({
  model: xai('grok-4.7'),
  prompt: 'Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}',
});

console.log(text);
```

For multi-turn chat, reasoning, and structured outputs, see the Text Generation Guide (https://docs.grok.com/developers/model-capabilities/text/generate-text). For agentic coding workflows, see the Grok Build overview (https://docs.grok.com/build). For AI teammates on a cloud computer, see Grok Bot (https://docs.grok.com/grok-bot/overview).

### Step 5: Generate an image

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.image.sample(
    prompt="A futuristic city skyline at sunset",
    model="grok-imagine-image-2.0",
)

print(response.url)
```

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

response = client.images.generate(
    model="grok-imagine-image-2.0",
    prompt="A futuristic city skyline at sunset",
)

print(response.data[0].url)
```

```javascript
import { xai } from '@ai-sdk/xai';
import { generateImage } from 'ai';

const { image } = await generateImage({
  model: xai.image('grok-imagine-image-2.0'),
  prompt: 'A futuristic city skyline at sunset',
});

console.log(image.base64);
```

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A futuristic city skyline at sunset"
  }'
```

For more advanced use cases like batch generation, aspect ratio control, and image editing, check out the Image Generation Guide (https://docs.grok.com/developers/model-capabilities/images/generation).

## Notes

- As of 2026-12-23 the examples on the official page use `https://api.grok.com/v1`. This skill keeps `api.x.ai`: no official announcement of a host change, switch date or status of the old host was found in the release notes. Source: https://docs.grok.com/developers/quickstart.md
- Base URL for OpenAI-compatible clients is `https://api.x.ai/v1`; the API key is read from `XAI_API_KEY`.
- This is the xAI Grok API, unrelated to the inference service spelled "Groq".
- Next steps listed by the source: TypeScript SDK (https://docs.grok.com/developers/sdk/typescript, "Official typed ESM client for Node.js"), Streaming, Files & Collections, Tools ("Web search, X search, code execution, and function calling"), Models, Pricing, Grok Bot ("AI teammates on a persistent cloud computer"), Grok Build ("Agentic coding in the desktop app and terminal").
- Source: https://docs.grok.com/developers/quickstart (retrieved 2026-12-07)

## Related

- [Overview](./overview.md)
- [Grok 4.7](./grok-4-7.md)
- [Models](./models.md)
- [Pricing](./pricing.md)
