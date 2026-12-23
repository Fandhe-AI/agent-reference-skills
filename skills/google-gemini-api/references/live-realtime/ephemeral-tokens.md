---
source: https://ai.google.dev/gemini-api/docs/live-api/ephemeral-tokens
---

# Ephemeral tokens

Short-lived authentication tokens for accessing the Gemini API (`BidiGenerateContent` Live API sessions) through WebSockets from a user's device (client-to-server), reducing the security risk of exposing API keys.

## Signature / Usage

Create a token (Python):

```python
import datetime
from google import genai

now = datetime.datetime.now(tz=datetime.timezone.utc)

client = genai.Client(http_options={"api_version": "v1beta"})

token = client.auth_tokens.create(
    config = {
    'uses': 1, # The ephemeral token can only be used to start a single session
    'expire_time': now + datetime.timedelta(minutes=30), # Default is 30 minutes in the future
    # 'expire_time': '2025-05-17T00:00:00Z',   # Accepts isoformat.
    'new_session_expire_time': now + datetime.timedelta(minutes=1), # Default 1 minute in the future
  }
)

# You'll need to pass the value under token.name back to your client to use it
```

JavaScript:

```javascript
import { GoogleGenAI } from "@google/genai";

const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const expireTime = new Date(Date.now() + 30 * 60 * 1000).toISOString();

const token = await client.authTokens.create({
    config: {
      uses: 1, // The default
      expireTime: expireTime, // Default is 30 mins
      newSessionExpireTime: new Date(Date.now() + (1 * 60 * 1000)), // Default 1 minute in the future
    },
  });
```

REST:

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "uses": 1,
    "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
    "newSessionExpireTime": "YYYY-MM-DDTHH:MM:SSZ"
  }'
```

Lock the token to a set of configurations (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

token = client.auth_tokens.create(
    config = {
    'uses': 1,
    'live_connect_constraints': {
        'model': 'gemini-live-1',
        'config': {
            'session_resumption':{},
            'response_modalities':['AUDIO']
        }
    },
    }
)

# You'll need to pass the value under token.name back to your client to use it
```

Lock the token to a set of configurations (REST, `bidiGenerateContentSetup`):

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "uses": 1,
    "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
    "bidiGenerateContentSetup": {
      "model": "models/gemini-live-1",
      "sessionResumption": {},
      "generationConfig": {
        "responseModalities": ["AUDIO"]
      }
    }
  }'
```

Connect with the token (JavaScript):

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

// Use the token generated in the "Create an ephemeral token" section here
const ai = new GoogleGenAI({
  httpOptions: { apiVersion: "v1beta" },
  apiKey: token.name
});
const model = 'gemini-live-1';
const config = { responseModalities: [Modality.AUDIO] };

async function main() {

  const session = await ai.live.connect({
    model: model,
    config: config,
    callbacks: { ... },
  });

  // Send content...

  session.close();
}

await main();
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `uses` | int | Number of sessions the token can start (`1` is the default) |
| `expireTime` / `expire_time` | timestamp | Time to send messages over the connection; default 30 minutes in the future, must be less than 20 hours in the future |
| `newSessionExpireTime` / `new_session_expire_time` | timestamp | Time to start new Live API sessions with the token; default 1 minute in the future, must be less than 20 hours in the future |
| `liveConnectConstraints` / `live_connect_constraints` | object | Lock the token to a `model` and `config` (e.g. `sessionResumption`, `responseModalities`); the REST field is `bidiGenerateContentSetup`. Python can lock a subset of fields with `lock_additional_fields` |

## Notes

- These are `BidiGenerateContent` tokens (`/v1beta/auth_tokens`) for `gemini-live-1`, `gemini-4-live`, `gemini-4-live-translate`, and `gemini-transcribe-live-1`. Live Interactions (WebRTC or WebSocket, including `gemini-live-duplex-1`) uses separate interaction-scoped tokens from `/v1beta/interactions/{id}/auth_tokens` (see [Live Interactions API](./live-interactions.md)); the two are not interchangeable.
- Ephemeral tokens are only compatible with the Live API at this time, and only with the `v1beta` API version. SDK 3.x defaults to `v1`, so set `v1beta` explicitly when creating the client (see `references/migration/api-versions.md`).
- Observed with google-genai 2.31.0 (2026-10-16; not re-measured on 3.x): it emits an ExperimentalWarning when connecting to Live with an ephemeral token unless the client uses `http_options={"api_version": "v1alpha"}`, while this page and the REST endpoint document `v1beta`.
- Flow: the client authenticates with your backend, the backend requests a token from the Gemini API provisioning service, and the client uses the token (`token.name`) as if it were an API key.
- Within the `expireTime` window use `sessionResumption` to reconnect when a connection reaches its lifetime: roughly every 60 minutes on `gemini-live-1` and `gemini-4-live` (`GoAway` around 57 minutes), or every 10 minutes on earlier conversational Live models. The same token can be reused even with `uses: 1`.
- Without the SDK, pass the token in an `access_token` query parameter, or in an HTTP `Authorization` header prefixed by the auth-scheme `Token`.
- Best practices: set a short expiration with `expire_time`; tokens expire, requiring re-provisioning; verify secure authentication for your own backend; avoid ephemeral tokens for backend-to-Gemini connections.
- These tokens apply only to the Gemini Live API; for the OpenAI Realtime API see the openai-realtime-audio skill.
- Source: https://aistudio.google.com/docs/live-api/ephemeral-tokens (fetched 2026-12-23).
- Source for the 20-hour limits: https://aistudio.google.com/api-reference/generate-content/create-token (fetched 2026-12-23).

## Related

- [Get started with Live API (WebSockets)](./get-started-websocket.md)
- [Session management with Live API](./session-management.md)
- [Live API overview](./overview.md)
