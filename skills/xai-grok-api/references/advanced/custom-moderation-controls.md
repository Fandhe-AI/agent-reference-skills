---
source: https://docs.grok.com/developers/advanced-api-usage/custom-moderation-controls
---

# Custom moderation controls

Add a `guidelines` array to a request to set how Grok further handles specific content categories.

## Signature / Usage

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Write a short story about a knight.",
    "guidelines": [
      { "type": "policy", "category": "violence", "behavior": "decline" },
      { "type": "policy", "category": "nsfw", "behavior": "decline" }
    ]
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
    guidelines=[
        {"type": "policy", "category": "violence", "behavior": "decline"},
        {"type": "policy", "category": "nsfw", "behavior": "decline"},
    ],
)
chat.append(user("Write a short story about a knight."))

response = chat.sample()
print(response.content)
```

### OpenAI SDK (Python)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

response = client.responses.create(
    model="grok-4.7",
    input="Write a short story about a knight.",
    extra_body={
        "guidelines": [
            {"type": "policy", "category": "violence", "behavior": "decline"},
            {"type": "policy", "category": "nsfw", "behavior": "decline"},
        ],
    },
)

print(response.output_text)
```

## Options / Props

| Category | Behavior | What Grok does |
|----------|----------|----------------|
| `nsfw` | `decline` | Avoids sexual innuendo or sexualized conversations. Still answers educational and clinical questions about sexual topics. |
| `violence` | `decline` | Avoids depictions of graphic violence. Engages with history and news without graphic detail. |
| `profanity` | `decline` | Writes without using profanity. Declines when the request is for profanity alone, or when the request is highly offensive. |

### Errors

| Status | Cause |
|--------|-------|
| `422` | The `category` or `behavior` is not a known value. The error lists the valid values. |
| `400` | The same category appears more than once. |
| `400` | The `type` is not `"policy"`. |
| `400` | The `behavior` is a known value, but is not supported for that `category`. The message names both, such as `behavior GUIDELINE_BEHAVIOR_ALLOW is not supported for guideline category GUIDELINE_CATEGORY_VIOLENCE`. |
| `400` | The request cannot use guidelines. The message names the model or deferred completions. |

## Notes

- Guidelines table: Each entry in `guidelines` has three fields: `type` (always `"policy"`), a `category`, and the `behavior`.
- Today the only behavior is `decline`. Categories you leave out keep the model's default moderation behavior. The response has the same shape as a response without guidelines.
- Guidelines apply only to the request that carries them. To apply them to a whole conversation, send them on every request. In the xAI Python SDK, `chat.create` stores them on the chat, so every `sample` call sends them.
- The OpenAI SDKs do not define `guidelines`. With the OpenAI Python SDK, pass it in `extra_body`; the OpenAI JavaScript SDK sends it with the other request parameters. On Chat Completions, add the same array as a top-level field of the request body, at the same level as `messages`.
- Not supported with multi-agent models such as `grok-4.20-multi-agent` or with deferred completions (`400`: `` `guidelines` are not supported on model "grok-4.20-multi-agent" `` or `` `guidelines` are not supported with deferred completions ``).
- Separately, current Grok text models reject `stop` and `n` greater than 1 (`Model grok-4.7 does not support parameter stop.`, `Batch sampling (n > 1) is not supported for this model.`), with or without `guidelines`.
- In the xAI Python SDK, an unknown category or behavior raises `ValueError` before sending; other errors come back as a gRPC `INVALID_ARGUMENT` status.
- Accepted on Chat Completions, the Responses API, and `chat.create` in the xAI Python SDK.
- Source: https://docs.grok.com/developers/advanced-api-usage/custom-moderation-controls (retrieved 2026-12-07)

## Related

- [Deferred chat completions](./deferred-chat-completions.md)
