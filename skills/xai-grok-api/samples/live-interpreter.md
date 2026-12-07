---
source: https://docs.grok.com/cookbook/examples/live-interpreter
---

# Live Interpreter

Cookbook voice interpreter in which a browser connects straight to the realtime voice API using a short-lived client secret, so the API key stays on the server.

## Signature / Usage

Run the web app (Node.js 22.13 or later and a microphone; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/live-interpreter/typescript
npm install
npm run web
```

Try a session without a microphone from the terminal:

```bash
npm start
npm start -- --to fr "Where can I buy a ticket for tonight's concert?"
```

The page sends the token as a WebSocket subprotocol:

```javascript
new WebSocket("wss://api.x.ai/v1/realtime", ["xai-client-secret." + token])
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/live-interpreter/typescript` assumes you start there.
- The server mints the token with `client.voice.clientSecrets.create()`. The token sets the model (`grok-voice-think-fast-2.0`) and turns reasoning off, opens only one session, and expires after 60 seconds; the session keeps going afterwards.
- Browsers cannot set WebSocket headers, hence the subprotocol. The SDK has no realtime client and refuses to run in a browser without `dangerouslyAllowBrowser`, which would expose the API key.
- The SDK's types let the token carry only the model and the reasoning setting; the prompt, voice, server-side turn detection, 24 kHz PCM audio, and the `grok-transcribe` model go in `session.update` after `session.created`.
- The page sends the microphone in 100 ms chunks of base64 PCM with `input_audio_buffer.append` and reads captions from `conversation.item.input_audio_transcription.updated` and `response.output_audio_transcript.delta`.
- A minute of interpreting costs $0.08; `response.done` reports `usage.billable_audio_seconds`. Stop the session when done.
- Source: https://docs.grok.com/cookbook/examples/live-interpreter (retrieved 2026-12-07)

## Related

- [Voice overview](../references/media/voice-overview.md)
- [Ephemeral tokens](../references/media/ephemeral-tokens.md)
