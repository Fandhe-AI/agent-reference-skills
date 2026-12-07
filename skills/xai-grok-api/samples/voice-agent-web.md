---
source: https://docs.grok.com/cookbook/examples/voice-agent-web
---

# Web Voice Agent

Cookbook browser voice agent: a React client talks to a Python or Node.js backend that proxies a WebSocket to the Grok API realtime voice.

## Signature / Usage

Start one backend (all use port 8000, so only one at a time):

```bash
cd xai/backend-python
./start.sh
```

```bash
cd xai/backend-nodejs
./start.sh
```

Start the frontend, then open `http://localhost:5173`:

```bash
cd client
./start.sh
```

Both backends expose the same REST and WebSocket API:

```
GET  /                      - Service info
GET  /health                - Health check
POST /sessions              - Create session
GET  /sessions              - List sessions
DELETE /sessions/:id        - Delete session
```

Client to server WebSocket messages (all xAI API events are forwarded back to the client):

```json
{"type": "input_audio_buffer.append", "audio": "base64..."}
{"type": "input_audio_buffer.commit"}
{"type": "response.create"}
```

Backend environment variables:

```bash
# API key
XAI_API_KEY=your_key

# API endpoint
API_URL=wss://api.x.ai/v1/realtime

# Server configuration (same for all)
PORT=8000
VOICE=ara
INSTRUCTIONS="You are a helpful voice assistant. You are speaking to a user in real-time over audio. Keep your responses conversational and concise since they will be spoken aloud."
```

## Notes

- The `cd` paths (`xai/backend-python`, `xai/backend-nodejs`, `client`) are relative to this example's directory in the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); the source does not give the full path from the repository root.
- The frontend is backend-agnostic: stop one backend, start the other, refresh the browser, and click START.
- The WebSocket endpoint is `WS /ws/:session_id`. Audio is PCM16, mono, base64 in JSON messages, in chunks of about 100 ms, at the browser's native sample rate, which the frontend detects and sets on the session. Server-side VAD is used.
- The source says these are example implementations for learning and development, not production-ready without additional hardening. Mobile browsers are not officially supported.
- For a browser that connects to the realtime API without a backend proxy, see the live-interpreter sample.
- Source: https://docs.grok.com/cookbook/examples/voice-agent-web (retrieved 2026-12-07)

## Related

- [Voice overview](../references/media/voice-overview.md)
- [Ephemeral tokens](../references/media/ephemeral-tokens.md)
