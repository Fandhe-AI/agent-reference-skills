---
source: https://docs.grok.com/developers/model-capabilities/audio/ephemeral-tokens
---

# Ephemeral tokens

Ephemeral tokens provide secure, short-lived authentication for client-side applications connecting to the Speech to Speech API from browsers or mobile apps, so the API key is not exposed.

## Signature / Usage

Endpoint: `POST https://api.x.ai/v1/realtime/client_secrets`

```bash
curl --url https://api.x.ai/v1/realtime/client_secrets   -H "Content-Type: application/json"   -H "Authorization: Bearer $XAI_API_KEY"   --data '{
    "expires_after": {
      "seconds": 300
    }
  }'

# Note: Does not support "session" or "expires_after.anchor" fields
```

Server endpoint example (FastAPI):

```python
# Example ephemeral token endpoint with FastAPI

import os
import httpx
from fastapi import FastAPI

app = FastAPI()
SESSION_REQUEST_URL = "https://api.x.ai/v1/realtime/client_secrets"
XAI_API_KEY = os.getenv("XAI_API_KEY")

@app.post("/session")
async def get_ephemeral_token():
    # Send request to SpaceXSI endpoint to retrieve the ephemeral token
    async with httpx.AsyncClient() as client:
        response = await client.post(
            url=SESSION_REQUEST_URL,
            headers={
                "Authorization": f"Bearer {XAI_API_KEY}",
                "Content-Type": "application/json",
            },
            json={"expires_after": {"seconds": 300}},
        )

    # Return the response body from SpaceXSI with ephemeral token
    return response.json()
```

Using the token (same as an API key):

```python
import os
import websockets

base_url = "wss://api.x.ai/v1/realtime?model=grok-voice-latest"

# Connect with API key in authorization header
async with websockets.connect(
    uri=base_url,
    ssl=True,
    additional_headers={"Authorization": f"Bearer {OBTAINED_EPHEMERAL_TOKEN}"}
) as websocket:
    # WebSocket connection is now authenticated
    pass
```

### Browser WebSocket authentication

To send the token from the browser, add it with the prefix `xai-client-secret.` to the `sec-websocket-protocol` header:

```javascript
new WebSocket("wss://api.x.ai/v1/realtime", [`xai-client-secret.${OBTAINED_EPHEMERAL_TOKEN}`]);
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| expires_after.seconds | integer | Token lifetime in seconds (example: `300`). `session` and `expires_after.anchor` are not supported |

## Notes

- Flow: your server requests a token using your API key; passes it to the client; the client uses it to authenticate the WebSocket; the token expires automatically after the configured duration.
- Never expose your API key in client-side code; always use ephemeral tokens for browser and mobile apps.
- The FastAPI `/session` endpoint above is the official example and has no caller authentication; in production, authenticate the requesting user before minting a token (otherwise anyone can mint tokens billed to your key) and check the upstream status before returning the body. Keep `expires_after.seconds` short.
- Source inconsistency: this page says `session` is not supported, but the REST reference (rest-api/realtime-client-secrets-create.md) and the TypeScript SDK page (sdk/realtime-client-secrets.md) list an optional `session` object and a 3600-second maximum for `expires_after.seconds` (default 600).
- Distinct from OpenAI Realtime ephemeral client secrets (openai-realtime-audio).
- Source: https://docs.grok.com/developers/model-capabilities/audio/ephemeral-tokens (retrieved 2026-12-07)

## Related

- [Speech to speech](./speech-to-speech.md)
- [Voice overview](./voice-overview.md)
