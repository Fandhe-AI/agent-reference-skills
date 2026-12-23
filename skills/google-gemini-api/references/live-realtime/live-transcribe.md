---
source: https://ai.google.dev/gemini-api/docs/live-api/live-transcribe
---

# Live transcription

Low-latency, real-time speech-to-text over the Live API using the `gemini-transcribe-live-1` model, with interim and finalized transcripts, language detection, custom vocabulary, smart transcription, and VAD strategies.

## Signature / Usage

Python:

```python
import asyncio
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})
model = "gemini-transcribe-live-1"

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=[],  # Automatic language detection
    ),
)

async def main():
    async with client.aio.live.connect(model=model, config=config) as session:
        print("Session established with Live Transcription")

        # Receive transcription events
        async for response in session.receive():
            server_content = response.server_content
            if server_content and server_content.input_transcription:
                print("Transcript:", server_content.input_transcription.text)

if __name__ == "__main__":
    asyncio.run(main())
```

JavaScript:

```javascript
import { GoogleGenAI, Modality } from '@google/genai';

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });
const model = 'gemini-transcribe-live-1';

const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {
    languageCodes: [], // Automatic language detection
  },
};

async function main() {
  const session = await ai.live.connect({
    model: model,
    config: config,
    callbacks: {
      onopen: () => console.log('Connected to Live Transcription'),
      onmessage: (message) => {
        const content = message.serverContent;
        if (content?.inputTranscription) {
          console.log('Transcript:', content.inputTranscription.text);
        }
      },
      onerror: (e) => console.error('Error:', e.message),
      onclose: (e) => console.log('Connection closed:', e.reason),
    },
  });
}

await main();
```

WebSocket:

Adapted (not in the official docs): `onmessage` is async and reads Blob frames with `event.data.text()` before `JSON.parse`.

```javascript
const API_KEY = "YOUR_API_KEY";
const MODEL_NAME = "gemini-transcribe-live-1";
const WS_URL = `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent?key=${API_KEY}`;

const websocket = new WebSocket(WS_URL);

websocket.onopen = () => {
  console.log('WebSocket connected');

  const setupMessage = {
    setup: {
      model: `models/${MODEL_NAME}`,
      generationConfig: {
        responseModalities: ['TEXT'],
      },
      inputAudioTranscription: {
        languageCodes: []
      }
    }
  };
  websocket.send(JSON.stringify(setupMessage));
};

websocket.onmessage = async (event) => {
  const raw = typeof event.data === 'string' ? event.data : await event.data.text();
  const response = JSON.parse(raw);
  const content = response.serverContent;
  if (content?.inputTranscription) {
    console.log('Transcript:', content.inputTranscription.text);
  }
};
```

Smart transcription (JavaScript); each `inputTranscription` then carries the whole session transcript, so replace the client buffer instead of appending:

```javascript
const config = {
  responseModalities: [Modality.TEXT],
  inputAudioTranscription: {
    mode: 'SMART',
  },
};
```

Smart transcription (WebSocket setup message):

```javascript
const setupMessage = {
  setup: {
    model: 'models/gemini-transcribe-live-1',
    generationConfig: {
      responseModalities: ['TEXT'],
    },
    inputAudioTranscription: {
      mode: 'SMART',
    },
  },
};
websocket.send(JSON.stringify(setupMessage));
```

Interim and final transcripts, sending audio, ending the stream (Python):

```python
async def receive_transcripts(session):
    async for response in session.receive():
        server_content = response.server_content
        if not server_content:
            continue

        # Real-time interim hypothesis (updates dynamically as user speaks)
        if server_content.interim_input_transcription:
            interim_text = server_content.interim_input_transcription.text
            print(f"\r[Interim] {interim_text}", end="", flush=True)

        # Finalized transcript (emitted on speech completion)
        if server_content.input_transcription:
            final_text = server_content.input_transcription.text
            print(f"\n[Final] {final_text}")

# Stream a raw PCM audio chunk
await session.send_realtime_input(
    audio=types.Blob(
        data=audio_chunk_bytes,
        mime_type="audio/pcm;rate=16000"
    )
)

# Signal the end of the audio stream when finished
await session.send_realtime_input(audio_stream_end=True)
```

Language hint, custom vocabulary, smart transcription (Python):

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=["es-ES"],
    ),
)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        language_codes=[],
        custom_vocabulary=["Gemini", "Kubernetes", "BigQuery"],
    ),
)

config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    input_audio_transcription=types.AudioTranscriptionConfig(
        mode="SMART",
    ),
)
```

Manual VAD (push-to-talk):

```python
config = types.LiveConnectConfig(
    response_modalities=["TEXT"],
    realtime_input_config=types.RealtimeInputConfig(
        automatic_activity_detection=types.AutomaticActivityDetection(
            disabled=True
        )
    ),
    input_audio_transcription=types.AudioTranscriptionConfig(),
)

async with client.aio.live.connect(model=model, config=config) as session:
    # Button pressed: signal speech start
    await session.send_realtime_input(activity_start=types.ActivityStart())

    # Stream audio chunks...
    await session.send_realtime_input(audio=types.Blob(data=chunk, mime_type="audio/pcm;rate=16000"))

    # Button released: signal speech end
    await session.send_realtime_input(activity_end=types.ActivityEnd())
```

Constrained ephemeral token (REST):

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/auth_tokens" \
  -H "x-goog-api-key: ${GEMINI_API_KEY}" \
  -H "Content-Type: application/json" \
  -d '{
    "uses": 1,
    "expireTime": "YYYY-MM-DDTHH:MM:SSZ",
    "bidiGenerateContentSetup": {
      "model": "models/gemini-transcribe-live-1",
      "generationConfig": {
        "responseModalities": ["TEXT"]
      },
      "inputAudioTranscription": {
        "languageCodes": []
      }
    }
  }'
```

## Options / Props

| Parameter | Type | Description |
|---|---|---|
| `language_codes` | Array of strings | BCP-47 language codes (e.g., `["en-US"]`). If omitted or empty (`[]`), the model automatically detects the language and handles multilingual speech. |
| `custom_vocabulary` | Array of strings | Up to 1,000 custom terms, acronyms, brand names, or proper nouns to bias speech recognition. |
| `mode` | String | `"VERBATIM"` (default) or `"SMART"`. `SMART` removes filler words, formats lists, corrects disfluencies, and enables voice editing across turns by default. |
| `source_text` | String | *(Smart mode only)* Optional initial reference text (up to 64 KiB) to edit, rewrite, or format by spoken instructions. Requires `mode` `"SMART"`; accepted only during session setup. Later turns automatically edit the previous turn's finalized transcript. |
| `automatic_activity_detection.disabled` | Boolean | Set to `true` to disable automatic voice activity detection and manually send `activityStart` and `activityEnd` signals. |

Server response fields:

| Field | Description |
|---|---|
| `server_content.interim_input_transcription` | Low-latency, interim partial transcription hypothesis emitted continuously while the user is actively speaking. In `"SMART"` mode, streams the literal spoken instruction rather than the edited document, so do not overwrite the document buffer with it. |
| `server_content.input_transcription` | Finalized, authoritative input transcript emitted when a speech turn finishes, with the detected `language_code` when available. `"VERBATIM"` emits only the current speech segment (append it); `"SMART"` emits the complete text for the session so far (replace the buffer). If a voice edit clears all text, `text` is unset (treat as `""`). |

## Notes

- `gemini-transcribe-live-1` is a drop-in upgrade from `gemini-3.5-transcribe-live`: 88 languages, 8 kHz and 16 kHz PCM, 1,000-term custom vocabulary, and Smart transcription with multi-turn voice editing.
- Adapted: the WebSocket example handles Blob frames like the official WebSocket quickstart and Live translation examples do; the official example on this page calls `JSON.parse(event.data)` directly.
- Live Agent vs Live Transcription: transcription is a dedicated speech recognition pipeline (`response_modalities=["TEXT"]`, continuous stream, audio-only raw 16-bit PCM input) supporting speech biasing, language detection, automatic, manual, and hybrid VAD, Smart transcription, and voice editing (`source_text`). Function calling and Google Search are not supported (model page).
- Audio: raw 16-bit PCM at 16 kHz or 8 kHz (mono, little-endian); chunk size 100 ms (1,024 to 2,048 frames at 16 kHz, or 800 frames at 8 kHz); MIME type `audio/pcm;rate=16000` or `audio/pcm;rate=8000`, matching the sample rate.
- Hybrid VAD: keep server-side automatic VAD on and send `audio_stream_end` when a client-side VAD detects the end of speech; server VAD is the fallback.
- Limitations: sessions support continuous streaming for up to 10 minutes; speaker diarization is not supported (use the non-streaming audio transcription endpoint); word-level timestamps are not supported (utterance-level only); custom vocabulary supports up to 1,000 terms; `word_timestamp=true` or `diarization=true` in `input_audio_transcription` returns `400 INVALID_ARGUMENT` in all modes; `SMART` voice editing has an effective 8,192-token per-turn output cap, so long documents (about 30 KiB or more) can be silently truncated.
- Voice editing: pair it with manual VAD so that pauses do not split an edit instruction. After manual keyboard edits, reconnect with the updated `source_text`.
- Ephemeral tokens (v1beta) are recommended for client-to-server applications. Raw WebSocket clients using one must connect to `BidiGenerateContentConstrained?access_token=...`; `BidiGenerateContent` fails with `WS 1008`.
- The page lists the supported languages with BCP-47 codes for the live transcription model (e.g. `en-US`, `ja-JP`, `cmn-Hans-CN`, `es-419`); see the official page for the full table.
- Availability: Live API is v1beta only. For non-streaming audio files see the multimodal-input transcribe page.
- Source: https://aistudio.google.com/docs/live-api/live-transcribe and https://aistudio.google.com/docs/models/gemini-transcribe-live-1 (fetched 2026-12-23).

## Related

- [Live translation](./live-translate.md)
- [Live API capabilities guide](./capabilities.md)
- [Ephemeral tokens](./ephemeral-tokens.md)
