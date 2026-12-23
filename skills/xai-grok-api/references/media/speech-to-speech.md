---
source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech
---

# Speech to Speech

Real-time voice applications powered by Grok. Stream audio and text bidirectionally via WebSocket (`wss://api.x.ai/v1/realtime`) for voice assistants, phone agents, and interactive voice systems.

## Signature / Usage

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
        # Configure session
        await ws.send(json.dumps({
            "type": "session.update",
            "session": {
                "voice": "eve",
                "instructions": "You are a helpful assistant.",
                "turn_detection": {"type": "server_vad"}
            }
        }))
        
        # Send a text message
        await ws.send(json.dumps({
            "type": "conversation.item.create",
            "item": {"type": "message", "role": "user", 
                     "content": [{"type": "input_text", "text": "Hello!"}]}
        }))
        await ws.send(json.dumps({"type": "response.create"}))
        
        # Receive audio/text responses
        async for msg in ws:
            event = json.loads(msg)
            print(f"Event: {event['type']}")

asyncio.run(voice_agent())
```

### Model selection

Pass `model` as a query parameter; use a versioned name to pin to a specific release.

```python
MODEL = "grok-voice-latest"
url = f"wss://api.x.ai/v1/realtime?model={MODEL}"
```

### Selecting a voice and audio format

```python
# Configure session with a specific voice
session_config = {
    "type": "session.update",
    "session": {
        "voice": "eve",  # any built-in voice or custom voice ID
        "instructions": "You are a helpful assistant.",
        # Audio format settings (these are the defaults if not specified)
        "audio": {
            "input": {"format": {"type": "audio/pcm", "rate": 24000}},
            "output": {"format": {"type": "audio/pcm", "rate": 24000}}
        }
    }
}

await ws.send(json.dumps(session_config))
```

### Audio transport (binary frames)

```python
session_config = {
    "type": "session.update",
    "session": {
        "audio": {
            "input": {
                "format": {"type": "audio/pcm", "rate": 24000},
                "transport": "binary",
            },
            "output": {
                "format": {"type": "audio/pcm", "rate": 24000},
                "transport": "binary",
            },
        },
    },
}
await ws.send(json.dumps(session_config))

# Send mic audio as raw PCM16 little-endian frames (not base64 JSON)
await ws.send(pcm16_bytes)  # WebSocket binary message

# Receive: binary messages are audio; text messages are JSON events
async for message in ws:
    if isinstance(message, bytes):
        # raw PCM16 (or Opus packets if format is audio/opus)
        play(message)
    else:
        event = json.loads(message)
        # response.done, transcripts, etc.
```

### Pronunciation replacements

```python
await ws.send(json.dumps({
    "type": "session.update",
    "session": {
        "voice": "eve",
        "instructions": "You are a helpful assistant.",
        "replace": {"Acme Mobile": "Acme Mobull"}
    }
}))
```

### Language hint and keyterms

```python
await ws.send(json.dumps({
    "type": "session.update",
    "session": {
        "audio": {
            "input": {
                "transcription": {
                    "language_hint": "ja"
                }
            }
        }
    }
}))
```

```python
await ws.send(json.dumps({
    "type": "session.update",
    "session": {
        "audio": {
            "input": {
                "transcription": {
                    "keyterms": ["SpaceXSI", "Grok", "Understand The Universe"]
                }
            }
        }
    }
}))
```

### Force message

```python
await ws.send(json.dumps({
    "type": "conversation.item.create",
    "item": {
        "type": "force_message",
        "role": "assistant",
        "interruptible": False,
        "content": [{"type": "output_text", "text": "This call is being recorded."}]
    }
}))
# Do NOT send response.create — the force_message IS the turn.
```

### Per-response instructions

```python
await ws.send(json.dumps({
    "type": "response.create",
    "response": {
        "instructions": "Respond in Spanish for this turn only."
    }
}))
```

### Session resumption

```python
import json, websockets

# resume_id is None on a fresh conversation; pass the saved id to resume.
async def connect(resume_id=None):
    url = f"wss://api.x.ai/v1/realtime?model={MODEL}"
    if resume_id:
        url += f"&conversation_id={resume_id}"

    async with websockets.connect(url, additional_headers=headers) as ws:
        # Opt in to resumption (required to cache and to replay).
        await ws.send(json.dumps({
            "type": "session.update",
            "session": {"resumption": {"enabled": True}},
        }))

        async for raw in ws:
            event = json.loads(raw)
            if event["type"] == "conversation.created":
                # Server-assigned id. Save it and pass it as
                # ?conversation_id= on your next connect to resume.
                saved_id = event["conversation"]["id"]
            # ... handle the rest of the session
```

### Migrating from OpenAI Realtime (raw WebSocket)

```python
import os
import websockets

# Before (OpenAI)
# url = "wss://api.openai.com/v1/realtime?model=gpt-4o-realtime-preview"
# headers = {"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"}

# After (SpaceXSI)
url = "wss://api.x.ai/v1/realtime?model=grok-voice-latest"
headers = {"Authorization": f"Bearer {os.environ['XAI_API_KEY']}"}

async with websockets.connect(url, additional_headers=headers) as ws:
    # Your existing event handling code works as-is
    pass
```

## Options / Props

### Models

| Model | Description |
|-------|-------------|
| `grok-voice-latest` | Alias for `grok-voice-3.0` |
| `grok-voice-3.0` | Flagship voice model |
| `grok-voice-2.0`  | Previous-generation voice model |

### Session parameters (`session.update`)

| Parameter | Type | Description |
|-----------|------|-------------|
| `instructions` | string | System prompt. See the Prompting guide for the recommended structure. |
| `reasoning.effort` | `"high"` \| `"none"` optional | Controls whether the model uses reasoning. Defaults to `"high"`. |
| `voice` | string | Voice selection: any built-in voice (e.g. `eve`) or a custom voice ID |
| `tools` | array | Tools available to the voice agent. Supports `file_search`, `web_search`, `x_search`, `mcp`, and `function` types. |
| `turn_detection.type` | string \| null | `"server_vad"` for automatic detection, `null` for manual text turns |
| `turn_detection.idle_timeout_ms` | number optional | When set, the server proactively re-engages the user if no speech is detected for this many milliseconds after the assistant finishes responding. The timer re-arms after every response, so it fires repeatedly each `idle_timeout_ms` until the user speaks. Default: `null`. |
| `resumption.enabled` | boolean optional | Opt in to Session Resumption: the server caches conversation turns keyed by `conversation_id` and replays them on reconnect so the model stays conditioned on prior context. Defaults to `false`. |
| `audio.input.format.type` | string | Input codec: `"audio/pcm"`, `"audio/pcmu"`, `"audio/pcma"`, or `"audio/opus"` |
| `audio.input.format.rate` | number | Input sample rate (PCM only): 8000, 16000, 22050, 24000, 32000, 44100, 48000 |
| `audio.input.transport` | `"json"` \| `"binary"` optional | Wire path for input audio. Default: `"json"` (base64 in `input_audio_buffer.append`). `"binary"`: raw codec bytes as WebSocket binary frames. |
| `audio.output.format.type` | string | Output codec: `"audio/pcm"`, `"audio/pcmu"`, `"audio/pcma"`, or `"audio/opus"` |
| `audio.output.format.rate` | number | Output sample rate (PCM only): 8000, 16000, 22050, 24000, 32000, 44100, 48000 |
| `audio.output.format.ptime_ms` | `10` \| `20` optional | Output packet duration in ms (`audio/opus` only). Default: `10`. |
| `audio.output.transport` | `"json"` \| `"binary"` optional | Wire path for assistant audio. Default: `"json"` (base64 in `response.output_audio.delta` / `response.audio.delta`). `"binary"`: raw codec bytes as WebSocket binary frames. Mid-session changes apply at the next response boundary. |
| `audio.input.transcription.language_hint` | string | BCP-47 language code (e.g. `"ja"`, `"ar"`, `"es-MX"`, `"pt-BR"`) to bias ASR transcription toward a specific language. Can be updated mid-session. |
| `audio.input.transcription.keyterms` | array | List of key terms (e.g. product names, proper nouns) to bias transcription toward. Max 100 terms, each up to 50 characters. Can be updated mid-session. |
| `audio.output.speed` | number | Playback speed multiplier for assistant audio output. Range: 0.7–1.5. Default: `1.0`. Values below 1.0 slow down speech; values above 1.0 speed it up. |
| `replace` | object optional | Map of phrases to spoken substitutions applied to the model's output before TTS, e.g. `{"Acme Mobile": "Acme Mobull"}`. Fixes pronunciation by changing the spoken audio without altering the transcript. |

### Audio formats

| Format | Encoding | Container Types | Sample Rate |
|--------|----------|-----------------|-------------|
| **`audio/pcm`** (Default) | Linear16, Little-endian | Raw, WAV, AIFF | Configurable |
| **`audio/pcmu`** | G.711 μ-law (Mulaw) | Raw | 8000 Hz |
| **`audio/pcma`** | G.711 A-law | Raw | 8000 Hz |
| **`audio/opus`** | Opus | Raw packets (one packet per payload) | 24000 Hz |

| Sample Rate | Quality | Description |
|------------:|---------|-------------|
| **8000 Hz** | Telephone | Narrowband, suitable for voice calls |
| **16000 Hz** | Wideband | Good for speech recognition |
| **22050 Hz** | Standard | Balanced quality and bandwidth |
| **24000 Hz** (Default) | High | Recommended for most use cases |
| **32000 Hz** | Very High | Enhanced audio clarity |
| **44100 Hz** | CD Quality | Standard for music / media |
| **48000 Hz** | Professional | Studio-grade audio |

### Audio transport

| | **Input** | **Output** |
|---|-----------|------------|
| **`json`** (default) | Base64 in `input_audio_buffer.append` | Base64 in `response.output_audio.delta` / `response.audio.delta` |
| **`binary`** | Raw codec bytes as WebSocket **binary** frames (no protocol header) | Same binary frames; lifecycle events (`response.created`, `response.done`, transcripts, etc.) stay JSON |

### Supported languages

| Language | Code |
|----------|------|
| English | `en` |
| Arabic (Egypt) | `ar-EG` |
| Arabic (Saudi Arabia) | `ar-SA` |
| Arabic (United Arab Emirates) | `ar-AE` |
| Bengali | `bn` |
| Chinese (Simplified) | `zh` |
| French | `fr` |
| German | `de` |
| Hindi | `hi` |
| Indonesian | `id` |
| Italian | `it` |
| Japanese | `ja` |
| Korean | `ko` |
| Portuguese (Brazil) | `pt-BR` |
| Portuguese (Portugal) | `pt-PT` |
| Russian | `ru` |
| Spanish (Mexico) | `es-MX` |
| Spanish (Spain) | `es-ES` |
| Turkish | `tr` |
| Vietnamese | `vi` |

### Force message fields

| Field | Required | Default | Description |
|-------|----------|---------|-------------|
| `item.type` | Yes | — | Must be `"force_message"` |
| `item.content[].text` | Yes | — | Verbatim text to synthesize via TTS |
| `item.interruptible` | No | `true` | When `false`, caller audio is dropped until playback completes |

### OpenAI Realtime API compatibility

| Unsupported server event | Notes |
|---|---|
| `conversation.item.done` | Not emitted. |
| `conversation.item.input_audio_transcription.failed` | Not emitted. |
| `conversation.item.input_audio_transcription.segment` | Not supported. |
| `conversation.item.retrieved` | Not supported. |
| `output_audio_buffer.started` | WebRTC/SIP only. |
| `output_audio_buffer.stopped` | WebRTC/SIP only. |
| `output_audio_buffer.cleared` | WebRTC/SIP only. |
| `rate_limits.updated` | Not emitted. |

## Notes

- Supported languages: 20+ languages; the model detects the input language and responds in the same language with no configuration.
- OpenAI Realtime API compatibility: Unsupported client events: `conversation.item.retrieve` (not supported); `output_audio_buffer.clear` (WebRTC/SIP only).
- OpenAI Realtime API compatibility: xAI extensions: `force_message` (new `conversation.item.create` item type), `resumption` (field on `session.update`), `replace` (field on `session.update`).
- Authentication: ephemeral tokens (recommended, short-lived tokens for browsers and mobile apps) or an API key in the `Authorization` header (server-side only). Browsers do not support WebSocket headers; pass an ephemeral token prefixed `xai-client-secret.` in the WebSocket protocol.
- Events: once the WebSocket is open, client events provide conversation information and user audio; server events include audio and text responses. The full event reference is in the xAI API reference (voice, realtime). Key events used here: `session.update`, `session.updated`, `conversation.item.create`, `response.create`, `response.output_audio.delta`, `response.done`, `input_audio_buffer.append` / `commit` / `clear`, `conversation.created`, `conversation.item.created`.
- Upgrading from Grok Voice 2.0: `grok-voice-latest` points to `grok-voice-3.0`, so alias users already run 3.0. Grok Voice 2.0 is deprecated; if you pin `grok-voice-2.0`, set `model` to `grok-voice-3.0`. The API is unchanged (same endpoint, session parameters, events, and price). Pin a versioned model in production for stability.
- Voices: the same roster works across Speech to Speech and Text to Speech; fetch via `GET /v1/tts/voices`; pass the lowercase voice ID as `voice`. A custom voice ID works the same way.
- Audio: with `turn_detection.type` = `server_vad`, only `input_audio_buffer.append` is needed; otherwise send `input_audio_buffer.commit` when the user finishes and `input_audio_buffer.clear` to discard uncommitted audio. Input and output formats are specified separately. Input dual-accept: when the input format is configured the server accepts both JSON append and binary frames; output is strict (only on `output.transport`). With Opus, each JSON `delta` / `audio` field or binary frame is one raw 24 kHz mono Opus packet. When `output.transport` is `"json"`, decode base64 PCM16 using the configured sample rate; for `"binary"`, play the frame payload directly.
- Replacements: matching is case-insensitive and needs whole-word boundaries (`Acme, Mobile`, `Acme-Mobile`, `Acme Mobiles` do not match); the longest match wins on shared prefixes; the map can be updated mid-session and is echoed on `session.updated`. The transcript keeps the original text.
- Language hint: use a BCP-47 code; for Spanish and Portuguese a regional variant is required (`es-MX`, `es-ES`, `pt-BR`, `pt-PT`; bare `es` / `pt` are not accepted); unrecognized codes are silently ignored and fall back to auto-detection. Specify a preferred language or accent in system instructions for consistent multilingual experiences.
- Force message: a verbatim TTS line without involving the model (greetings, compliance disclosures such as "This call is being recorded", IVR prompts). The server injects a full response lifecycle (`response.created`, `response.output_audio.delta`, `response.done`). `force_message` is an xAI extension and not part of the OpenAI Realtime API.
- Per-response `instructions` on `response.create` override the session prompt for that response only.
- Session resumption: by default a connection loses history when the WebSocket closes. Capture `conversation.created.conversation.id` and reconnect with `?conversation_id=<id>`; opt in on both sessions with `resumption.enabled: true`. Replayed turns arrive as `conversation.item.created`. Persisted: user and assistant transcripts, assistant tool calls, and `function_call_output` results. History is dropped after 30 minutes of inactivity.
- Best practices: start the WebSocket connection and microphone capture in parallel and buffer early audio (do not wait for `open`); convert to 24 kHz PCM16 little-endian, flush in ~100 ms messages; prefer ephemeral tokens; enable `server_vad`; match input/output format (24 kHz PCM) to avoid resampling; stream `response.output_audio.delta` immediately; reconnect gracefully with exponential backoff. To avoid audio overlap during tool calls, send `conversation.item.create` with the result immediately but wait for playback of the current turn to complete before `response.create`, showing a "thinking" indicator.
- Event naming differences vs OpenAI: OpenAI's `conversation.item.input_audio_transcription.delta` is `conversation.item.input_audio_transcription.updated` here, carrying the cumulative transcript (may include corrections); only emitted when `audio.input.transcription.model` is `"grok-transcribe"`.
- Migrating from OpenAI Realtime: change the base URL to `wss://api.x.ai/v1/realtime` and swap the API key; with the OpenAI SDK set `base_url="https://api.x.ai/v1"` and the model to `grok-voice-latest`. For `grok-voice-3.0`: simplify the system prompt, remove workaround prompting, and note reasoning is on by default (`reasoning.effort` `"high"`; `"none"` disables).
- Enterprise: telephony integration via SIP, WebSocket, or LiveKit with native G.711 μ-law/A-law; tool calling; 20+ languages with code-switching; domain terminology transcription.
- Tester apps: xai-cookbook examples (iOS Tester App, Web Agent over WebSocket, WebRTC Agent, Telephony Agent using Twilio).
- This is the xAI Grok realtime voice API; OpenAI-Realtime-compatible but a separate service (see openai-realtime-audio for OpenAI's).
- Source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech (retrieved 2026-12-07)

## Related

- [Speech to speech: tools](./speech-to-speech-tools.md)
- [Speech to speech: prompting guide](./speech-to-speech-prompting-guide.md)
- [Speech to speech: SIP phone calls](./speech-to-speech-sip.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
- [Custom voices](./custom-voices.md)
- [Voice overview](./voice-overview.md)
