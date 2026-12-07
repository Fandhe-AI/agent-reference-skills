---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# POST /v1/realtime/client_secrets

Create an ephemeral client secret for authenticating browser-side Realtime API connections.

## Signature / Usage

```
POST /v1/realtime/client_secrets
```

```bash
curl -s https://api.x.ai/v1/realtime/client_secrets \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "expires_after": {
      "seconds": 300
    }
  }'
```

Response example:

```json
{
  "value": "xai-realtime-client-secret-abc123...",
  "expires_at": 1750000000
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `expires_after` | object | — | — |
| `expires_after.seconds` | integer | — | Number of seconds until the client secret expires. Maximum: 3600 (1 hour). Defaults to 600 (10 minutes) when omitted. |
| `session` | object \| null | — | Optional initial session configuration to bind to the client secret. This JSON value is stored alongside the secret and applied when the WebSocket connection opens. |
| `session.model` | "grok-voice-latest" \| "grok-voice-3.0" \| "grok-voice-2.0" | — | Model to use for the session. Use grok-voice-latest for the best experience. |
| `session.reasoning` | object | — | Reasoning settings for models that support them. |
| `session.reasoning.effort` | "high" \| "none" | — | Controls whether the model uses reasoning. Defaults to `high`. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `value` | string | required | The ephemeral token value. Use as a Bearer token in the WebSocket `Authorization` header, or in the `sec-websocket-protocol` header with prefix `xai-client-secret.`. |
| `expires_at` | integer | required | Unix timestamp (seconds) when this client secret expires. |

## Notes

- Ephemeral client secrets are not supported for SIP `call_id` sessions (see [realtime-websocket.md](./realtime-websocket.md)).
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [realtime-websocket.md](./realtime-websocket.md)
