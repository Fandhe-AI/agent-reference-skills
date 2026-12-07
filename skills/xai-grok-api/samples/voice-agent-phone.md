---
source: https://docs.grok.com/cookbook/examples/voice-agent-phone
---

# Phone Voice Agent

Cookbook voice agent reachable by phone: Twilio Media Streams to your Node.js server, which relays μ-law audio to the Grok API realtime voice over a WebSocket.

## Signature / Usage

Quick start for the native implementation:

```bash
cd xai
npm install

# Configure environment
cp .env.example .env
# Edit .env with your keys

# Start server
npm run dev

# Expose to internet (for Twilio)
ngrok http 3000

# Configure Twilio webhook with ngrok URL
# Call your Twilio number!
```

Environment variables:

```bash
# Required
XAI_API_KEY=your_key_here
HOSTNAME=your-ngrok-domain.ngrok.app

# Optional (with defaults)
API_URL=wss://api.x.ai/v1/realtime
PORT=3000
```

Voice configuration sent as `session.update`:

Adapted (not in the official docs): set input and output to `audio/pcmu` (G.711 μ-law, fixed at 8000 Hz, so no `rate`) to match the Twilio μ-law passthrough, instead of the source's 24 kHz `audio/pcm` defaults, and removed the source comment that called those values the defaults.

```javascript
// In your code
const sessionConfig = {
  type: "session.update",
  session: {
    voice: "Ara", // Choose from: Ara, Rex, Sal, Eve, Leo
    instructions: "You are a helpful assistant.",
    audio: {
      input: { format: { type: "audio/pcmu" } },
      output: { format: { type: "audio/pcmu" } }
    }
  }
};
```

## Notes

- `cd xai` is relative to the example's directory in the official cookbook repository, `examples/voice-agent-phone/` in xai-cookbook (https://github.com/xai-org/xai-cookbook/blob/main/examples/voice-agent-phone/xai/).
- Set the Twilio phone number's voice webhook ("A call comes in") to `https://your-ngrok-url.ngrok.io/twiml` with method POST. Twilio credentials are configured in the Twilio Console, not as environment variables.
- Audio is μ-law (`audio/pcmu`) at 8 kHz, base64, passed through between Twilio and the xAI API without conversion; the source says the xAI API natively supports PCMU and PCMA.
- Run with `LOG_LEVEL=debug npm run dev` to enable debug logging.
- The source says these are example implementations for learning and development, not production-ready without additional hardening.
- Source inconsistency: the source describes μ-law (`audio/pcmu`) at 8 kHz passed through between Twilio and the xAI API without conversion, but its own voice configuration example sets input and output to `audio/pcm` at 24000 Hz (the API defaults); the Speech to Speech reference lists `audio/pcmu` as G.711 μ-law at 8000 Hz and says `rate` applies to `audio/pcm` only.
- Adapted from the official docs: the voice configuration example uses `audio/pcmu` for input and output (no `rate`), so the session matches the μ-law audio relayed to and from Twilio.
- Source: https://docs.grok.com/cookbook/examples/voice-agent-phone (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech (retrieved 2026-12-07)

## Related

- [Voice overview](../references/media/voice-overview.md)
- [Ephemeral tokens](../references/media/ephemeral-tokens.md)
