---
source: https://docs.grok.com/developers/model-capabilities/audio/voice
---

# Voice overview

The Grok Voice APIs offer voice capabilities powered by Grok, with enterprise-grade reliability and sub-second latency: Speech to Speech (realtime WebSocket agents), Text to Speech, Speech to Text, and Custom Voices.

## Signature / Usage

### Speech to Speech

Real-time, speech-to-speech voice agents over WebSockets, with low-latency turn-taking and tool use. For client-side apps, use ephemeral tokens.

```python
import asyncio
import json
import os
import websockets

async def voice_agent():
    async with websockets.connect(
        "wss://api.x.ai/v1/realtime?model=grok-voice-latest",
        additional_headers={"Authorization": f"Bearer {os.environ['XAI_API_KEY']}"}
    ) as ws:
        # Configure voice and enable tools
        await ws.send(json.dumps({
            "type": "session.update",
            "session": {
                "voice": "eve",
                "instructions": "You are a helpful customer support agent.",
                "turn_detection": {"type": "server_vad"},
                "tools": [{"type": "web_search"}]
            }
        }))
        
        # Stream audio and receive responses
        async for message in ws:
            event = json.loads(message)
            if event["type"] == "response.output_audio.delta":
                # Play audio: base64.b64decode(event["delta"])
                pass

asyncio.run(voice_agent())
```

### Text to Speech

Convert text to spoken audio with a large roster of expressive voices, inline speech tags (laughter, whispers, pauses), and output formats from high-fidelity MP3 to telephony μ-law. Unary requests or WebSocket streaming.

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Welcome to SpaceXSI. How can I help you today?",
    "voice_id": "eve",
    "language": "en"
  }' \
  --output welcome.mp3
```

### Speech to Text

Transcribe audio files in a single call or stream over WebSocket. Default model `grok-voice-transcribe-2.0`; 15 audio formats, word-level timestamps, multichannel, speaker diarization, Smart Turn end-of-turn detection, and 38+ languages.

```bash
curl -X POST https://api.x.ai/v1/stt \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F model=grok-voice-transcribe-2.0 \
  -F file=@recording.mp3
```

### Quick start: Custom voices

Clone a voice from a short reference clip, then use the resulting `voice_id` anywhere a built-in voice works:

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
# 1. Create a custom voice from a reference audio clip (max 120s).
curl -X POST https://api.x.ai/v1/custom-voices \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F "name=Friendly Narrator" \
  -F "language=en" \
  -F "file=@reference.wav;type=audio/wav"

# Response: { "voice_id": "nlbqfwie", ... }

# 2. Use the custom voice for TTS.
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello! This is my custom voice.",
    "voice_id": "nlbqfwie",
    "language": "en"
  }' \
  --output custom.mp3
```

## Notes

- Voices: the Speech to Speech API and Text to Speech share the full set of built-in voices; each has its own personality and tone and all can speak every supported language. `eve` is the default. The voice roster itself is rendered dynamically on the official page and is not in the source text; list it with `GET /v1/tts/voices`.
- The custom `voice_id` also works with the streaming TTS WebSocket and the Speech to Speech realtime API.
- Demo apps: xai-cookbook examples (Web Agent, Twilio Phone Agent, WebRTC Agent, iOS Tester App) under https://github.com/xai-org/xai-cookbook/tree/main/examples; integrations: LiveKit, Pipecat, Voximplant.
- Enterprise compliance & security (Zero Data Retention: audio processed in real time and never stored or used for training): SOC 2 Type II; HIPAA Eligible (BAA available); GDPR Compliant (data processing agreements and EU data residency options); data residency (regional processing); high availability (multi-region, custom SLAs for enterprise); SAML SSO, role-based access, and audit logging.
- xAI Grok Voice API (`api.x.ai`); distinct from the OpenAI Realtime API (openai-realtime-audio) and Gemini Live API (google-gemini-api).
- Adapted from the official docs: `-f` is added to the `curl` commands that write the response to a file with `--output`, so an HTTP error (for example `401` or `429`) makes `curl` fail instead of saving the JSON error body under an audio or document file name.
- Source: https://docs.grok.com/developers/model-capabilities/audio/voice (retrieved 2026-12-07)

## Related

- [Speech to speech](./speech-to-speech.md)
- [Text to speech](./text-to-speech.md)
- [Speech to text](./speech-to-text.md)
- [Custom voices](./custom-voices.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
