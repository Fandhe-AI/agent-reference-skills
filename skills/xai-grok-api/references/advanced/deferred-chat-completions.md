---
source: https://docs.grok.com/developers/advanced-api-usage/deferred-chat-completions
---

# Deferred chat completions

Create a chat completion, get a `request_id`, and retrieve the result later (exactly once, within 24 hours).

## Signature / Usage

Adapted (not in the official docs): The URL is double-quoted and the variable written as `${...}`, so a value taken from an API response is not word-split or glob-expanded.

```bash
RESPONSE=$(curl -s https://api.x.ai/v1/chat/completions \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $XAI_API_KEY" \
-d '{
    "messages": [
        {"role": "system", "content": "You are Zaphod Beeblebrox."},
        {"role": "user", "content": "126/3=?"}
    ],
    "model": "grok-4.7",
    "deferred": true
}')

REQUEST_ID=$(echo "$RESPONSE" | jq -r '.request_id')
echo "Request ID: $REQUEST_ID"

sleep 10

curl -s "https://api.x.ai/v1/chat/deferred-completion/${REQUEST_ID}" \
-H "Authorization: Bearer $XAI_API_KEY"
```

### xAI SDK

```python
import os
from datetime import timedelta

from xai_sdk import Client
from xai_sdk.chat import user, system

client = Client(api_key=os.getenv('XAI_API_KEY'))

chat = client.chat.create(
    model="grok-4.7",
    messages=[system("You are Zaphod Beeblebrox.")]
)
chat.append(user("126/3=?"))

# Poll the result every 10 seconds for a maximum of 10 minutes

response = chat.defer(
    timeout=timedelta(minutes=10), interval=timedelta(seconds=10)
)

# Print the result when it is ready

print(response.content)
```

### Python (requests + tenacity)

```python
import json
import os
import requests

from tenacity import retry, wait_exponential

headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {os.getenv('XAI_API_KEY')}"
}

payload = {
    "messages": [
        {"role": "system", "content": "You are Zaphod Beeblebrox."},
        {"role": "user", "content": "126/3=?"}
    ],
    "model": "grok-4.7",
    "deferred": True
}

response = requests.post(
    "https://api.x.ai/v1/chat/completions",
    headers=headers,
    json=payload
)
request_id = response.json()["request_id"]
print(f"Request ID: {request_id}")

@retry(wait=wait_exponential(multiplier=1, min=1, max=60),)
def get_deferred_completion():
    response = requests.get(f"https://api.x.ai/v1/chat/deferred-completion/{request_id}", headers=headers)
    if response.status_code == 200:
        return response.json()
    elif response.status_code == 202:
        raise Exception("Response not ready yet")
    else:
        raise Exception(f"{response.status_code} Error: {response.text}")

completion_data = get_deferred_completion()
print(json.dumps(completion_data, indent=4))
```

### Result body

The response body is the same as a non-deferred chat completion:

```json
{
  "id": "d98419d2-b389-4d3c-b281-2be770e551e9",
  "object": "chat.completion",
  "created": 1795495585,
  "model": "grok-4.7",
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "42.\n\nEven I, Zaphod Beeblebrox, former President of the Galaxy and owner of two heads and zero patience for arithmetic, can see that 126 divided by 3 is 42. The universe keeps insisting on that number. Rude, really.",
        "reasoning_content": "The user is asking for the result of 126 divided by 3.",
        "refusal": null
      },
      "finish_reason": "stop"
    }
  ],
  "usage": {
    "prompt_tokens": 1259,
    "completion_tokens": 55,
    "total_tokens": 1479,
    "prompt_tokens_details": {
      "text_tokens": 1259,
      "audio_tokens": 0,
      "image_tokens": 0,
      "cached_tokens": 1152
    },
    "completion_tokens_details": {
      "reasoning_tokens": 165,
      "audio_tokens": 0,
      "accepted_prediction_tokens": 0,
      "rejected_prediction_tokens": 0
    },
    "num_sources_used": 0,
    "cost_in_usd_ticks": 21100000
  },
  "system_fingerprint": "fp_b507827d1c19f448",
  "service_tier": "default"
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `deferred` | boolean | Request body field on `POST /v1/chat/completions`; the response contains a `request_id`. |
| `GET /v1/chat/deferred-completion/{request_id}` | endpoint | Returns the completion. `202 Accepted` with an empty body while not ready; `200` when ready. |
| `timeout` / `interval` | timedelta | `chat.defer()` arguments in the xAI SDK for total wait and poll interval. |

## Notes

- Deferred Chat Completions are available only via REST requests or the xAI SDK.
- The result can be requested exactly once within 24 hours, after which it is discarded.
- The deferred completion rate limit is the same as your chat completions rate limit.
- `deferred` works on Chat Completions only. The Responses API ignores `deferred: true`: the request runs synchronously and returns a normal completed response with no `request_id`.
- Reasoning models return a summary of their thinking in `message.reasoning_content`; it is a short summary, not the raw thinking trace.
- The official page's examples use third-party packages: `requests` and `tenacity` for Python, `axios` and `retry` for JavaScript, and `jq` for the shell example.
- Guidelines (custom moderation controls) are not supported with deferred completions.
- Adapted from the official docs: the `curl` URL that expands a shell variable holding an ID is double-quoted (`"https://...${REQUEST_ID}"` form), so a value taken from an API response is not word-split or glob-expanded.
- Source: https://docs.grok.com/developers/advanced-api-usage/deferred-chat-completions (retrieved 2026-12-07)

## Related

- [Custom moderation controls](./custom-moderation-controls.md)
- [Batch API](./batch-api.md)
