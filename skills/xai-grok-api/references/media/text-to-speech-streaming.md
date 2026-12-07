---
source: https://docs.grok.com/developers/model-capabilities/audio/text-to-speech#streaming-tts-websocket
---

# Streaming TTS (WebSocket)

Real-time text-to-speech over `wss://api.x.ai/v1/tts`. Text is streamed in as deltas and audio is streamed back as base64-encoded chunks, so audio can start playing before the full text is available.

## Signature / Usage

Open a WebSocket connection with query parameters to configure language, voice, and audio format:

```
GET /v1/tts?language=en&voice=eve&codec=mp3&sample_rate=24000&bit_rate=128000
Upgrade: websocket
Authorization: Bearer $XAI_API_KEY
```

Client to server (JSON text frames):

```json
{"type": "text.delta", "delta": "Here is some text. "}
{"type": "text.delta", "delta": "More text follows."}
{"type": "text.done"}
```

Server to client:

```json
{"type": "audio.delta", "delta": "<base64-encoded audio bytes>"}
{"type": "audio.done", "trace_id": "uuid"}
{"type": "audio.clear"}
{"type": "error", "message": "description"}
```

Session configuration (pronunciation replacements):

```json
{"type": "session.update", "replace": {"Acme Mobile": "Acme Mobull"}}
{"type": "text.delta", "delta": "Welcome to Acme Mobile."}
{"type": "text.done"}
```

Multi-utterance session:

```python
import asyncio
import base64
import json
import os

import websockets  # pip install websockets

XAI_API_KEY = os.environ["XAI_API_KEY"]

async def multi_turn_tts(language: str = "en", voice: str = "eve", codec: str = "mp3"):
    uri = f"wss://api.x.ai/v1/tts?language={language}&voice={voice}&codec={codec}"

    async with websockets.connect(
        uri,
        additional_headers={"Authorization": f"Bearer {XAI_API_KEY}"},
    ) as ws:
        # Turn 1
        await ws.send(json.dumps({"type": "text.delta", "delta": "Hello from turn one."}))
        await ws.send(json.dumps({"type": "text.done"}))

        turn1_audio = bytearray()
        async for msg in ws:
            event = json.loads(msg)
            if event["type"] == "audio.delta":
                turn1_audio.extend(base64.b64decode(event["delta"]))
            elif event["type"] == "audio.done":
                print(f"Turn 1: {len(turn1_audio):,} bytes")
                break
            elif event["type"] == "error":
                raise RuntimeError(event["message"])

        # Connection is still open — send turn 2
        await ws.send(json.dumps({"type": "text.delta", "delta": "And hello from turn two."}))
        await ws.send(json.dumps({"type": "text.done"}))

        turn2_audio = bytearray()
        async for msg in ws:
            event = json.loads(msg)
            if event["type"] == "audio.delta":
                turn2_audio.extend(base64.b64decode(event["delta"]))
            elif event["type"] == "audio.done":
                print(f"Turn 2: {len(turn2_audio):,} bytes")
                break
            elif event["type"] == "error":
                raise RuntimeError(event["message"])

asyncio.run(multi_turn_tts())
```

Cancellation (barge-in):

```python
import asyncio
import base64
import json
import os

import websockets  # pip install websockets

XAI_API_KEY = os.environ["XAI_API_KEY"]

async def tts_with_barge_in(language: str = "en", voice: str = "eve", codec: str = "mp3"):
    uri = f"wss://api.x.ai/v1/tts?language={language}&voice={voice}&codec={codec}"

    async with websockets.connect(
        uri,
        additional_headers={"Authorization": f"Bearer {XAI_API_KEY}"},
    ) as ws:
        # Start first utterance
        await ws.send(json.dumps({"type": "text.delta", "delta": "The answer to your question is a long explanation..."}))
        await ws.send(json.dumps({"type": "text.done"}))

        # Wait for audio to start, then cancel
        event = json.loads(await ws.recv())
        print(f"Got {event['type']} — cancelling")
        await ws.send(json.dumps({"type": "text.clear"}))

        async for msg in ws:
            if json.loads(msg)["type"] == "audio.clear":
                break

        # New utterance on the same connection
        await ws.send(json.dumps({"type": "text.delta", "delta": "Actually, let me start over."}))
        await ws.send(json.dumps({"type": "text.done"}))

        audio = bytearray()
        async for msg in ws:
            event = json.loads(msg)
            if event["type"] == "audio.delta":
                audio.extend(base64.b64decode(event["delta"]))
            elif event["type"] == "audio.done":
                print(f"New utterance: {len(audio):,} bytes")
                break

asyncio.run(tts_with_barge_in())
```

## Options / Props

### Connection query parameters

| Parameter | Required | Default | Accepted values |
|-----------|----------|---------|-----------------|
| `voice` | | | Any built-in voice ID or a custom voice ID |
| `language` | ✓ | | `auto` or BCP-47 codes (e.g. `en`, `zh`, `pt-BR`). |
| `codec` | | `mp3` | `mp3`, `wav`, `pcm`, `mulaw` (or `ulaw`), `alaw` |
| `sample_rate` | | `24000` | `8000`, `16000`, `22050`, `24000`, `44100`, `48000` |
| `bit_rate` | | `128000` | `32000`, `64000`, `96000`, `128000`, `192000` (MP3 only) |
| `speed` | | `1.0` | Speech speed multiplier (`0.7` to `1.5`) |
| `optimize_streaming_latency` | | `0` | `0` (off, best quality), `1` (moderate, lower time-to-first-audio), `2` (aggressive, lowest time-to-first-audio) |
| `text_normalization` | | `false` | `true`, `false` |
| `with_timestamps` | | `false` | `true`, `false`. When `true`, each `audio.delta` carries `audio_timestamps` and `audio_duration` for the characters in that chunk. |

### Client to server events

| Event | Description |
|-------|-------------|
| `text.delta` | A chunk of text to synthesize. Individual deltas are capped at **60,000 characters**. |
| `text.done` | Signals the end of the current utterance. The server will finish generating audio and send `audio.done`. |
| `text.clear` | Cancel the current utterance. The server stops generating audio, discards any buffered data, and responds with `audio.clear`. |
| `session.update` | Set or change the `replace` map for the session. Accepted at any point; it takes effect on the next utterance to begin. |

### Server to client events

| Event | Description |
|-------|-------------|
| `audio.delta` | A chunk of base64-encoded audio in the codec specified at connection time. When the connection was opened with `with_timestamps=true`, also carries `audio_timestamps` (`graph_chars` + `graph_times`) and `audio_duration` for the characters in that chunk. |
| `audio.done` | All audio for the current utterance has been sent. Includes a `trace_id` for debugging. |
| `audio.clear` | Confirms that the current utterance was cancelled in response to `text.clear`. The connection is ready for the next utterance. |
| `session.updated` | Acknowledges a `session.update` and echoes the `replace` map now in effect. |
| `error` | An error occurred. The `message` field contains a human-readable description. |

### Limits and behavior

| Property | Value |
|----------|-------|
| **Total text length** | No limit — send as many `text.delta` messages as needed |
| **Delta size** | Individual `text.delta` messages capped at 60,000 characters |
| **Concurrent sessions** | 50 per team |
| **Session permit TTL** | 600 seconds |
| **`replace` expansion** | An utterance whose text exceeds 240,000 characters after substitution ends the session |
| **Moderation** | Runs asynchronously on accumulated text after audio is sent (fail-open) |
| **Billing** | Recorded per session based on total input characters |

## Notes

- Source inconsistency: the REST API reference (https://docs.grok.com/developers/rest-api-reference/inference/voice, retrieved 2026-12-07) lists `optimize_streaming_latency` values `0` and `1` only (as strings for `POST /v1/tts`, as an integer for the streaming WebSocket), while the text-to-speech guides (https://docs.grok.com/developers/model-capabilities/audio/text-to-speech, retrieved 2026-12-07) also describe `2` (lowest time-to-first-audio). Use `0` or `1` if you need a value both sources document.
- Never expose your API key in client-side code; proxy WebSocket connections through your backend.
- An invalid `voice`, `language`, `codec`, or `sample_rate` is rejected before the WebSocket upgrade with an HTTP 400 or 404.
- The connection stays open after `audio.done`; send another `text.delta` then `text.done` for the next turn. Each `text.done` flushes accumulated text; audio of each turn is independent.
- `session.update` replies with `{"type": "session.updated", "replace": {...}}`. The map applies to every utterance for the life of the connection, including after `text.clear`. An utterance is spoken with the map in effect when its first text arrived, so a mid-utterance update takes effect on the next one. Matching runs across `text.delta` boundaries. The same map limits apply; a failing map is answered with an `error` frame, leaves the map unchanged and keeps the connection open, but a map that expands a turn past 240,000 characters ends the session.
- `text.clear` (barge-in) cancels the current utterance without reconnecting, avoiding the handshake latency (~600 ms for distant clients). It is safe at any time; if nothing is in progress the server answers `audio.clear` immediately. Clear the local playback buffer on `audio.clear`.
- Official page also has JavaScript and Swift versions of the multi-turn and barge-in examples.
- Source: https://docs.grok.com/developers/model-capabilities/audio/text-to-speech (retrieved 2026-12-07)

## Related

- [Text to speech](./text-to-speech.md)
- [Custom voices](./custom-voices.md)
- [Speech to speech](./speech-to-speech.md)
