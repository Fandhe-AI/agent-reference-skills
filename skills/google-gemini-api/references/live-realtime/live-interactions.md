---
source: https://aistudio.google.com/docs/live-api/live-interactions
---

# Live Interactions API

Bidirectional audio and video streaming over WebRTC and WebSockets on the Interactions API, for `gemini-live-1` and `gemini-live-duplex-1`. The endpoints and SDK helpers (`google-genai >= 3.11.0`, `@google/genai >= 3.11.0`) are `v1beta` and may change; sessions require `"store": false`.

## Signature / Usage

WebRTC over REST: create the interaction on your backend, mint an interaction-scoped token, then exchange SDP:

```bash
# 1. Create the live interaction on your backend (set store: false; omit input, or pass input with input_mode: "silent" to seed context).
INTERACTION_ID=$(curl -sS -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-live-1",
    "store": false,
    "system_instruction": "You are a helpful, concise voice assistant.",
    "generation_config": {
      "thinking_level": "low",
      "speech_config": [
        { "voice": "Fola", "language": "en-US" }
      ]
    }
  }' | jq -r '.id')

# 2. Mint an interaction-scoped ephemeral token.
AUTH_TOKEN=$(curl -sS -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions/${INTERACTION_ID}/auth_tokens" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}' | jq -r '.auth_token')
```

```bash
# Exchange your local SDP offer (with an "events" DataChannel) for an answer.
curl -sS -X POST \
  "https://generativelanguage.googleapis.com/v1beta/interactions/${INTERACTION_ID}:webrtc?auth_token=${AUTH_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"offer_sdp": "<LOCAL_SDP_OFFER>"}'
```

WebSocket from a Python server:

```python
import asyncio
import base64
import contextlib
import wave
from google import genai

CHUNK_BYTES = 3200  # 100 ms of 16 kHz, 16-bit mono PCM


async def main() -> None:
  client = genai.Client(http_options={"api_version": "v1beta"})

  # Load a 16 kHz, 16-bit mono PCM clip and append 2 s of silence for auto VAD.
  with open("input_16k.pcm", "rb") as f:
    pcm_bytes = f.read() + bytes(16000 * 2 * 2)

  interaction = await client.aio.interactions.create(
      model="gemini-live-1",
      store=False,
      system_instruction="You are a helpful, concise voice assistant.",
      generation_config={
          "thinking_level": "low",
          "speech_config": [{"voice": "Fola", "language": "en-US"}],
          "audio_config": {
              "input_stream": "audio/pcm;rate=16000",
              "vad_mode": "auto",
          },
      },
      api_version="v1beta",
  )

  output_pcm = bytearray()

  async with client.aio.interactions.connect(
      interaction.id, api_version="v1beta"
  ) as session:
    stop_sending = asyncio.Event()

    async def send_audio() -> None:
      # Stream 100 ms PCM audio chunks at real-time pace.
      for offset in range(0, len(pcm_bytes), CHUNK_BYTES):
        if stop_sending.is_set():
          break
        chunk = pcm_bytes[offset : offset + CHUNK_BYTES]
        await session.send(
            {
                "event_type": "input.audio.append",
                "data": base64.b64encode(chunk).decode("ascii"),
            }
        )
        await asyncio.sleep(0.1)

    async def recv_events() -> None:
      transcripts: dict[str, tuple[str, list[str]]] = {}
      received_audio = False
      complete_sent = False

      try:
        async for event in session.receive():
          etype = event.event_type
          if etype == "output.audio.append" and event.data:
            received_audio = True
            output_pcm.extend(base64.b64decode(event.data))
          elif etype == "output.transcript.start":
            transcripts[event.transcript_id] = (
                getattr(event, "source", "model") or "model",
                [],
            )
          elif (
              etype == "output.transcript.delta"
              and getattr(event, "transcription_type", None) != "interim"
              and getattr(event, "text", None)
          ):
            if event.transcript_id in transcripts:
              transcripts[event.transcript_id][1].append(event.text)
          elif etype == "output.transcript.stop":
            entry = transcripts.pop(event.transcript_id, None)
            if entry:
              print(f"[{entry[0]}] {''.join(entry[1])}")
          elif (
              etype == "interaction.status_update"
              and event.status == "idle"
              and received_audio
              and not complete_sent
          ):
            # Wait for idle (not the first output.audio.stop) when thinking is on.
            stop_sending.set()
            complete_sent = True
            await session.complete()
          elif etype == "interaction.completed":
            break
          elif etype == "error":
            print("Server error:", event)
            break
      finally:
        stop_sending.set()

    sender = asyncio.create_task(send_audio())
    receiver = asyncio.create_task(recv_events())
    try:
      done, _ = await asyncio.wait(
          {sender, receiver}, return_when=asyncio.FIRST_COMPLETED
      )
      for task in done:
        task.result()
      if not receiver.done():
        await receiver
    finally:
      stop_sending.set()
      for task in (sender, receiver):
        if not task.done():
          task.cancel()
          with contextlib.suppress(asyncio.CancelledError):
            await task

  with wave.open("output_24k.wav", "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(24000)
    wav.writeframes(bytes(output_pcm))


asyncio.run(main())
```

Mint and revoke a token.

Adapted (not in the official docs): the official example also prints the token value; only the expiry is printed here.

```python
from datetime import datetime, timedelta, timezone
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Create a token valid for 1 hour.
token = client.interactions.auth_tokens.create(
    interaction.id,
    expire_time=datetime.now(timezone.utc) + timedelta(hours=1),
    api_version="v1beta",
)
print("Expires:", token.expires_at)

# Revoke the token when no longer needed.
client.interactions.auth_tokens.delete(
    interaction.id,
    token.auth_token,
    api_version="v1beta",
)
```

Declare tools and answer a `function_call`:

```python
WEATHER_TOOL = {
    "type": "function",
    "name": "get_weather",
    "description": "Get the current weather for a city.",
    "parameters": {
        "type": "object",
        "properties": {
            "location": {"type": "string", "description": "City name"},
        },
        "required": ["location"],
    },
}

interaction = await client.aio.interactions.create(
    model="gemini-live-1",
    store=False,
    system_instruction="Call get_weather when asked about weather.",
    tools=[WEATHER_TOOL, {"type": "google_search"}],
    generation_config={"thinking_level": "low"},
    api_version="v1beta",
)

# Inside your receive loop:
if event.event_type == "function_call":
  await session.send(
      {
          "event_type": "function_result",
          "call_id": event.call_id,
          "name": event.name,
          "is_error": False,
          "result": {
              "location": (getattr(event, "arguments", None) or {}).get(
                  "location", "San Francisco"
              ),
              "temperature": "66F",
              "condition": "Sunny",
          },
      }
  )
```

Reconnect on `interaction.requires_reconnection`:

```python
async def run_with_reconnect(client, interaction_id: str) -> None:
  while True:
    reconnect = False
    async with client.aio.interactions.connect(
        interaction_id, api_version="v1beta"
    ) as session:
      async for event in session.receive():
        if event.event_type == "interaction.requires_reconnection":
          reconnect = True
          break
        if event.event_type == "interaction.completed":
          return
    if not reconnect:
      return
```

## Options / Props

| Capability | `gemini-live-1` | `gemini-live-duplex-1` |
| --- | --- | --- |
| Status | Stable (GA); Free and Paid | `v1beta`; Free and Paid; not for always-on applications |
| Paradigm | Turn-based with barge-in | Full-duplex overlapping stream |
| Transports | Live Interactions (WebRTC, WebSocket) and `BidiGenerateContent` | Live Interactions (WebRTC, WebSocket) only |
| Input | 16 kHz PCM, 1 FPS JPEG, text turns (`input`), silent history seeding (`input_mode: "silent"`) | 16 kHz PCM, 1 FPS JPEG, silent history seeding; no mid-session text turns |
| `thinking_level` | `minimal` (default), `low`, `medium`, `high` | `low`, `medium` (default), `high`; `minimal` rejected |
| Turn completion and interruption | `output.audio.stop`, `interaction.status_update` (`idle`), `output.interrupted` | Continuous 24 kHz stream without `output.interrupted` |
| Manual VAD (`vad_mode: "manual"`) | WebSocket only | Not supported |
| `interaction.update` | API-key sessions (rejected on `auth_tokens/...`) | Custom-function `tools`-only on API-key sessions |

| Method and path | Auth | Purpose |
| --- | --- | --- |
| `POST /v1beta/interactions` | API key | Create a live interaction (set `model`, `"store": false`); returns `id`. Omit `input`, or pass it with `input_mode: "silent"` to seed context |
| `POST /v1beta/interactions/{id}/auth_tokens` | API key | Mint a reusable token scoped to the interaction (`expire_time`: 30 min default, 20 h max) |
| `DELETE /v1beta/interactions/{id}/auth_tokens/{token}` | API key | Revoke a token (REST: the 64-character hex suffix in `{token}`) |
| `POST /v1beta/interactions/{id}:webrtc` | `auth_token` or API key | Exchange `offer_sdp` for `answer_sdp` |
| `WSS /v1beta/interactions/live` | `x-goog-api-key` header or `?auth_token=` | Bidirectional JSON event stream |

WebRTC (browser and mobile; native audio / video tracks plus the `"events"` DataChannel) rejects manual VAD and audio events on the DataChannel. WebSocket (server backends) streams base64 16 kHz PCM in and 24 kHz PCM out; over WebSocket, `gemini-live-duplex-1` also needs continuous silence chunks (see [Full-duplex guide](./duplex.md)).

## Notes

- Never embed `GEMINI_API_KEY` in browser or mobile code; mint the token on the backend with the shortest `expire_time` that covers the session and revoke it when done. A `?auth_token=` value is part of the URL and can end up in logs.
- In the browser, `@google/genai` connects with `interactions.connect` and an `InteractionWebRTCTransport`, with the token passed as `apiKey`.
- With `thinking_level` `low`, `medium`, or `high`, `output.audio.stop` ends one audio stream, not the turn; wait for `interaction.status_update` with `status: "idle"`.
- To add or replace custom tools with `interaction.update` on `gemini-live-1` under `low`, `medium`, or `high` thinking, declare at least one custom function at session creation.
- A token gates connection and reconnection handshakes only; a connected session continues until disconnected or completed.
- Reconnection is client-driven. Connections drain periodically (up to 60 minutes per stream leg); in-memory state lasts up to 24 hours from creation while active and does not survive host task restarts. Without a connected client, `gemini-live-1` keeps state up to 1 hour, while idle or detached `gemini-live-duplex-1` sessions end after a 60-second `session_idle_timeout`.
- One attached transport per `interaction.id`; `previous_interaction_id` and cross-session persistence are not supported.
- Inline `input` turns on `gemini-live-1` accept text and base64 media only (no File API URIs). Video frames faster than 1 FPS per `stream_id` are dropped silently.
- For `BidiGenerateContent` tokens (`/v1beta/auth_tokens`) see [Ephemeral tokens](./ephemeral-tokens.md); they are a different mechanism.
- Full wire event schemas are on the source page and not reproduced here.
- The token example does not print `auth_token`, because it is a credential that would end up in logs (adapted from the official example).
- Source: https://aistudio.google.com/docs/live-api/live-interactions (fetched 2026-12-23).

## Related

- [Full-duplex guide (Duplex 1)](./duplex.md)
- [Live API overview](./overview.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
