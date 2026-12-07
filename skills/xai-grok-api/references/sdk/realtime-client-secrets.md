---
source: https://docs.grok.com/developers/sdk/typescript/voice
---

# Realtime client secrets

Authenticate browser-based realtime voice sessions with a short-lived ephemeral client secret minted on your server instead of exposing your API key.

## Signature / Usage

```typescript
const secret = await client.voice.clientSecrets.create({
  expires_after: { seconds: 300 },
});
```

## Notes

- Send `secret.value` to the browser and pass `xai-client-secret.<value>` as the WebSocket subprotocol when connecting to `wss://api.x.ai/v1/realtime`.
- Secrets expire after 10 minutes by default (`expires_after.seconds` maxes out at 3,600). You can also pass `session` to preconfigure `model`, `instructions`, `turn_detection`, and `reasoning` for the session.
- Guide: https://docs.grok.com/developers/model-capabilities/audio/ephemeral-tokens
- Source: https://docs.grok.com/developers/sdk/typescript/voice (retrieved 2026-12-07)

## Related

- [Custom voices](./custom-voices.md)
- [Text to speech](./text-to-speech.md)
