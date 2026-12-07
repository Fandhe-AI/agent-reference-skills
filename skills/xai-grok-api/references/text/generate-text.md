---
source: https://docs.grok.com/developers/model-capabilities/text/generate-text
---

# Generate text

The Responses API (`POST https://api.x.ai/v1/responses`) is the preferred way of interacting with Grok models. It allows optional stateful interactions, where previous input prompts, reasoning content, and model responses are stored on SpaceXSI's servers.

## Signature / Usage

Set the API key from the Grok Console API Keys page, then create a response.

```bash
export XAI_API_KEY="your_api_key"
```

```python
import os
import httpx
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
    timeout=httpx.Timeout(3600.0), # Override default timeout with longer timeout for reasoning models
)

response = client.responses.create(
    model="grok-4.7",
    input=[
        {"role": "system", "content": "You are Grok, an AI agent built to answer helpful questions."},
        {"role": "user", "content": "How big is the universe?"},
    ],
)

print(response)

# The response ID that can be used to continue the conversation later

print(response.id)
```

```bash
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -m 3600 \
  -d '{
    "model": "grok-4.7",
    "input": [
        {
            "role": "system",
            "content": "You are Grok, an AI agent built to answer helpful questions."
        },
        {
            "role": "user",
            "content": "How big is the universe?"
        }
    ]
}'
```

xAI SDK (Python):

```python
import os
from xai_sdk import Client
from xai_sdk.chat import user, system

client = Client(
    api_key=os.getenv("XAI_API_KEY"),
    timeout=3600,
)

chat = client.chat.create(model="grok-4.7", store_messages=True)
chat.append(system("You are Grok, an AI agent built to answer helpful questions."))
chat.append(user("How big is the universe?"))
response = chat.sample()

print(response)

# The response ID that can be used to continue the conversation later

print(response.id)
```

## Notes

- Stateful storage is on by default. Responses are stored for 30 days; within 30 days the response ID can retrieve or continue a conversation. To continue after 30 days, store the response history and the encrypted thinking content locally and pass them in a new request body.
- The xAI SDK for Python (`xai-sdk-python`, uses gRPC) covers all features and can be mixed with the Responses API. It also reaches Collections, Files, Image and Video generation, the Batch API, and API key information; the Responses API is more suited for chatbots and RESTful usage.
- Override the default client timeout with a longer one for reasoning models (the source examples use 3600 s for Python/curl and 900000 ms for JavaScript).
- The Vercel AI SDK (`@ai-sdk/xai`) example uses `generateText` with `xai('grok-4.7')` and exposes `response.id`.
- This is the xAI Grok API (`https://api.x.ai/v1`), which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill. It is unrelated to Groq (the inference service).
- Source: https://docs.grok.com/developers/model-capabilities/text/generate-text (retrieved 2026-12-07)

## Related

- [Conversation state](./conversation-state.md)
- [Encrypted reasoning content](./encrypted-reasoning.md)
- [Streaming](./streaming.md)
- [Best practices](./best-practices.md)
