---
source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-text
---

# Speech to Text

Transcribe audio files into text with a single API call (`POST https://api.x.ai/v1/stt`), or stream audio in real time over WebSocket (`wss://api.x.ai/v1/stt`). Supports 15 audio formats, word-level timestamps, multichannel transcription, text formatting, and redaction of sensitive data.

## Signature / Usage

```bash
curl -X POST https://api.x.ai/v1/stt \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F model=grok-voice-transcribe-2.0 \
  -F format=true \
  -F language=en \
  -F "keyterm=Understand The Universe" \
  -F file=@audio.mp3
```

```python
import os
import requests

response = requests.post(
    "https://api.x.ai/v1/stt",
    headers={"Authorization": f"Bearer {os.environ['XAI_API_KEY']}"},
    files={"file": ("audio.mp3", open("audio.mp3", "rb"), "audio/mpeg")},
    data=[
        ("model", "grok-voice-transcribe-2.0"),
        ("format", "true"),
        ("language", "en"),
        ("keyterm", "Understand The Universe"),
    ],
)
response.raise_for_status()

result = response.json()
print(result["text"])
print(f"Duration: {result['duration']}s")
for word in result.get("words", []):
    print(f"  {word['start']:.2f}s - {word['end']:.2f}s: {word['text']}")
```

### Response

```json
{
  "text": "The balance is $167,983.15.",
  "language": "en",
  "duration": 3.45,
  "words": [
    { "text": "The", "start": 0.24, "end": 0.48 },
    { "text": "balance", "start": 0.48, "end": 0.96 },
    { "text": "is", "start": 0.96, "end": 1.12 },
    { "text": "$167,983.15.", "start": 1.12, "end": 3.20 }
  ]
}
```

| Field | Type | Description |
|-------|------|-------------|
| `text` | string | Full transcript text. |
| `language` | string | Detected language as a BCP-47 code (e.g. `en`, `es-mx`). |
| `duration` | number | Audio duration in seconds (3 d.p.). |
| `words` | array | Word-level segments with `text`, `start`, `end`, `speaker` (integer, only when `diarize=true`), and `redacted_text` (only when `show_redacted_text=true`). |
| `channels` | array | Per-channel transcripts (only when `multichannel=true`). Each entry has `index`, `text`, and `words`. |

### Redaction

```bash
curl -X POST https://api.x.ai/v1/stt \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F format=true \
  -F language=en \
  -F redact=pii \
  -F redact=pci \
  -F file=@call.mp3
```

```json
{
  "text": "Hi, my name is [NAME_1]. My card number is [CREDIT_CARD_1].",
  "language": "en",
  "duration": 8.673,
  "words": [
    { "text": "Hi,", "start": 0.12, "end": 0.34 },
    { "text": "my", "start": 0.601, "end": 0.721 },
    { "text": "name", "start": 0.761, "end": 0.901 },
    { "text": "is", "start": 0.921, "end": 1.001 },
    { "text": "[NAME_1]", "start": 1.082, "end": 1.422 },
    { "text": ".", "start": 1.522, "end": 2.003 },
    { "text": "My", "start": 2.444, "end": 2.564 },
    { "text": "card", "start": 2.604, "end": 2.824 },
    { "text": "number", "start": 2.864, "end": 3.084 },
    { "text": "is", "start": 3.145, "end": 3.225 },
    { "text": "[CREDIT_CARD_1]", "start": 3.325, "end": 8.092 },
    { "text": ".", "start": 8.192, "end": 8.372 }
  ]
}
```

`redact` accepts a group, a single type, or several of either:

| Value | Types |
|-------|-------|
| `pii` | `name`, `name_given`, `name_family`, `name_medical_professional`, `username`, `password`, `phone_number`, `email_address`, `ip_address`, `url`, `filename`, `location`, `location_address`, `location_city`, `location_state`, `location_zip`, `location_country`, `location_coordinate`, `ssn`, `passport_number`, `vehicle_id`, `healthcare_number`, `account_number`, `numerical_pii`, `dob`, `age`, `date`, `date_interval`, `time`, `duration`, `money`, `organization`, `organization_medical_facility`, `occupation`, `event`, `language`, `origin`, `religion`, `political_affiliation`, `marital_status`, `gender_sexuality`, `physical_attribute`, `zodiac_sign` |
| `pci` | `credit_card`, `credit_card_expiration`, `cvv` |
| `phi` | `condition`, `drug`, `dose`, `injury`, `blood_type`, `medical_process`, `statistics` |
| Ungrouped | `bank_account`, `routing_number`, `drivers_license`, `pin` |

### Streaming speech-to-text (WebSocket)

Endpoint `wss://api.x.ai/v1/stt`. Configuration is via URL query parameters — no setup message. Audio is sent as raw binary frames (no base64). Never expose your API key in client-side code; proxy WebSocket connections through your backend.

Client messages: binary frames (raw audio); `{"type": "finalize"}` forces the current utterance to finalize as `speech_final` (push-to-talk); `{"type": "audio.done"}` signals end of audio and triggers `transcript.done`.

```json
{"type": "Finalize"}
```

Per-channel finalize (multichannel only):

```json
{"type": "Finalize", "channel": 0}
```

Opus streaming example URL:

```
wss://api.x.ai/v1/stt?model=grok-voice-transcribe-2.0&encoding=opus&interim_results=true
```

Multichannel streaming example URL:

```
wss://api.x.ai/v1/stt?model=grok-voice-transcribe-2.0&sample_rate=16000&encoding=pcm&multichannel=true&channels=2&interim_results=true
```

Smart Turn example URL:

```
wss://api.x.ai/v1/stt?model=grok-voice-transcribe-2.0&sample_rate=16000&encoding=pcm&interim_results=true&smart_turn=0.7&smart_turn_timeout=3000
```

Example event with Smart Turn enabled:

```json
{
  "type": "transcript.partial",
  "text": "I will buy two of those, please.",
  "words": [...],
  "is_final": true,
  "speech_final": true,
  "start": 0.0,
  "duration": 2.4,
  "end_of_turn_confidence": 0.983
}
```

Full example:

```python
import asyncio
import json
import os

import websockets

API_KEY = os.environ["XAI_API_KEY"]
WS_URL = "wss://api.x.ai/v1/stt?model=grok-voice-transcribe-2.0&sample_rate=16000&encoding=pcm&interim_results=true&language=en&keyterm=Understand+The+Universe"

async def transcribe_stream(audio_file: str):
    headers = {"Authorization": f"Bearer {API_KEY}"}

    async with websockets.connect(WS_URL, additional_headers=headers) as ws:
        # Wait for server ready signal
        msg = json.loads(await ws.recv())
        assert msg["type"] == "transcript.created"
        print("Server ready")

        # Read raw PCM from a WAV file (skip 44-byte header)
        with open(audio_file, "rb") as f:
            f.read(44)  # Skip WAV header
            chunk_size = 16000 * 2 // 10  # 100ms of PCM16 at 16kHz

            while chunk := f.read(chunk_size):
                await ws.send(chunk)  # Send raw binary — no base64
                await asyncio.sleep(0.1)

        # Signal end of audio
        await ws.send(json.dumps({"type": "audio.done"}))

        # Collect events until transcript.done
        async for message in ws:
            event = json.loads(message)
            if event["type"] == "transcript.partial":
                prefix = "FINAL" if event["is_final"] else "partial"
                print(f"[{prefix}] {event['text']}")
            elif event["type"] == "transcript.done":
                print(f"\nFull transcript: {event['text']}")
                print(f"Duration: {event['duration']}s")
                break

asyncio.run(transcribe_stream("audio.wav"))
```

## Options / Props

### Model selection

| Model | Description |
|-------|-------------|
| `grok-voice-transcribe-2.0` | Our best transcription model. Default when `model` is omitted. |

### REST request body (`multipart/form-data`; `file` or `url` required)

| Parameter | Type | Default | Required | Description |
|-----------|------|---------|----------|-------------|
| `file` | file | | ✓† | Audio file to transcribe. Max **500 MB**. Must be the last field in the multipart form. |
| `url` | string | | ✓† | URL of an audio file to download and transcribe (server-side). |
| `model` | string | `grok-voice-transcribe-2.0` | | `grok-voice-transcribe-2.0` (default). |
| `audio_format` | string | | | Format hint for raw/headerless audio: `pcm`, `mulaw`, `alaw`. Container formats are auto-detected — do not set this field for MP3, WAV, etc. |
| `sample_rate` | integer | | | Sample rate in Hz. Only required for raw audio (`pcm`, `mulaw`, `alaw`). Supported: `8000`, `16000`, `22050`, `24000`, `44100`, `48000`. |
| `language` | string | | | Language code (e.g. `en`, `fr`, `de`). Biases transcription toward that language and selects the formatting rules for `format=true`. |
| `format` | boolean | `false` | | When `true`, enables Inverse Text Normalization — converts spoken numbers/currency to written form (e.g. "one hundred dollars" → "$100"). Requires `language`. |
| `multichannel` | boolean | `false` | | When `true`, transcribes each audio channel independently. Results returned in the `channels` array. |
| `channels` | integer | | | Number of audio channels (2–8). Only required for multichannel raw audio. Auto-detected for container formats. |
| `diarize` | boolean | `false` | | When `true`, enables speaker diarization. Each word in the response includes a `speaker` field (integer) identifying the detected speaker. |
| `keyterm` | string | | | A key term to bias transcription toward (e.g. product names, proper nouns). Repeat the field for multiple terms (e.g. `keyterm=Understand The Universe`). Max 100 terms, each up to 50 characters. |
| `filler_words` | boolean | `false` | | When `true`, filler words (e.g. "uh", "um", "er") are included in the transcript. When `false` (default), filler words are automatically removed from the transcript text and the `words` array. |
| `vad_threshold` | number | `0.5` | | Speech-probability threshold for the voice-activity gate (0.0–1.0). Audio segments scoring below the threshold are treated as non-speech and skipped for transcription. Lower values transcribe quieter or noisier speech (e.g. narrowband telephony) but may produce spurious text for background noise. `0` disables the gate. |
| `redact` | string | | | Types of sensitive data to replace with tags: `pii`, `pci`, `phi`, or a single type such as `ssn`. Repeat the field for multiple values. |
| `show_redacted_text` | boolean | `false` | | When `true`, each redacted word in the response includes a `redacted_text` field with the original words. Only applies with `redact`. |

### WebSocket query parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `sample_rate` | integer | `16000` | Audio sample rate in Hz. Ignored for `encoding=opus` — Opus packets are sample-rate-agnostic. |
| `encoding` | string | `pcm` | Audio encoding: `pcm`, `mulaw`, `alaw`, or `opus`. |
| `interim_results` | boolean | `false` | When `true`, emit partial transcripts `is_final=false` every ~500 ms. |
| `endpointing` | integer | `400` | Silence duration (ms) before utterance-final event. Range: 0–5000. `0` = fire on any VAD silence boundary. |
| `language` | string | | Language code (e.g. `en`, `fr`, `de`). Biases transcription and selects formatting rules for `format=true`. |
| `format` | boolean | `false` | When `true`, converts spoken numbers, currencies, and units to written form. Requires `language`. |
| `model` | string | `grok-voice-transcribe-2.0` | `grok-voice-transcribe-2.0` (default). |
| `diarize` | boolean | | When `true`, enables speaker diarization. Words include a `speaker` field identifying the detected speaker. |
| `filler_words` | boolean | `false` | When `true`, filler words (e.g. `uh`, `um`, `er`) are included in the transcript. When `false` (default), filler words are automatically removed. |
| `multichannel` | boolean | `false` | Per-channel transcription. Requires `channels` ≥ 2. Not supported with `encoding=opus`. |
| `channels` | integer | `1` | Number of interleaved audio channels (max 8). |
| `keyterm` | string | | A key term to bias transcription toward. Repeat the parameter for multiple terms (e.g. `keyterm=Understand+The+Universe`). Max 100 terms, each up to 50 characters. |
| `smart_turn` | number | | End-of-turn detection threshold (0.0–1.0). When set, enables Smart Turn — an ML model predicts whether the speaker has finished their thought at each silence boundary. |
| `smart_turn_timeout` | integer | | Maximum silence duration (ms) before forcing `speech_final`, even when the Smart Turn model predicts the speaker hasn't finished. Range: 1–5000. Only applies when `smart_turn` is enabled. |
| `vad_threshold` | number | `0.08` | Speech-probability threshold for the voice-activity gate (0.0–1.0). Lower values transcribe quieter or noisier speech but may produce spurious text for background noise. `0` disables the gate. Does not affect endpointing or `speech_final` timing. |
| `redact` | string | | Types of sensitive data to replace with tags. Repeat the parameter for multiple values. Interim results are not sent when set. |

### Server events

| Event | Description |
|-------|-------------|
| `transcript.created` | Server ready — wait for this before sending audio. |
| `transcript.partial` | Transcript result with `text`, `words`, `is_final`, `speech_final`, `start`, `duration`. Includes `channel_index` when `multichannel=true`. Includes `end_of_turn_confidence` when `smart_turn` is enabled. |
| `transcript.done` | Final transcript after `audio.done`. `duration` always present. Includes `channel_index` when `multichannel=true` — one event sent per channel. Connection closes after this. |
| `error` | Error with `message` field. Most errors (including undecodable audio frames) close the connection; client message parse errors keep it open. |

| `is_final` | `speech_final` | Meaning |
|:---:|:---:|---|
| `false` | `false` | **Interim** — text may change (only when `interim_results=true`) |
| `true` | `false` | **Chunk final** — text locked, ~3s of speech finalized. When `smart_turn` is enabled, silence pauses where the model's confidence is below the threshold are demoted to chunk final instead of utterance final. |
| `true` | `true` | **Utterance final** — speaker stopped, complete stitched utterance. When `smart_turn` is enabled, only fires when the model's end-of-turn confidence exceeds the threshold, or when `smart_turn_timeout` is exceeded. |

### Smart Turn thresholds

| Threshold | Behavior |
|-----------|----------|
| `0.5` | Balanced — catches most natural turn endings |
| `0.7` | Conservative — requires higher confidence to end a turn, better for dictation and number sequences |
| `0.9` | Very conservative — only ends on highly confident turn completions |

### Supported audio formats

| Raw format | `audio_format` value | Description |
|--------|---------------------|-------------|
| PCM | `pcm` | Signed 16-bit little-endian (2 bytes/sample) |
| µ-law | `mulaw` | G.711 µ-law (1 byte/sample) |
| A-law | `alaw` | G.711 A-law (1 byte/sample) |

### Error handling

| Status | Meaning | Action |
|--------|---------|--------|
| `200` | Success | Transcription in the response body |
| `400` | Bad request | Missing `file`/`url`, unsupported format, missing `sample_rate` for raw audio, `format=true` without `language`, unsupported `redact` value |
| `401` | Unauthorized | API key is missing or invalid |
| `413` | Payload too large | File exceeds 500 MB |
| `429` | Rate limited | Back off and retry with exponential delay |
| `502` | Bad gateway | URL download failed (when using `url`) |
| `503` | Service unavailable | Backend not available, or redaction could not run — retry |

## Notes

- REST request body table: † Either `file` or `url` must be provided.
- Supported audio formats: Container formats (auto-detected): WAV (`.wav`), MP3 (`.mp3`), OGG (`.ogg`), Opus (`.opus`), FLAC (`.flac`), AAC (`.aac`), MP4 (`.mp4`), M4A (`.m4a`), MKV (`.mkv`; supports MP3, AAC, and FLAC audio codecs), WebM (`.webm`; typically Opus audio from browsers), AVI (`.avi`), MOV (`.mov`).
- Supported audio formats: Limits: max file size 500 MB; mono, stereo, or up to 8 channels (with `multichannel=true`); sample rates `8000`, `16000`, `22050`, `24000`, `44100`, `48000` Hz.
- Supported languages: `grok-voice-transcribe-2.0` transcribes 38+ languages and detects the spoken language automatically (following mid-recording switches), so `language` is optional; set it when known to lean toward that language. Codes: Arabic `ar`, Bosnian `bs`, Bulgarian `bg`, Cantonese `yue`, Catalan `ca`, Chinese (Mandarin) `zh`, Croatian `hr`, Czech `cs`, Danish `da`, Dutch `nl`, English `en`, Filipino `fil`, Finnish `fi`, French `fr`, German `de`, Greek `el`, Hindi `hi`, Hungarian `hu`, Indonesian `id`, Italian `it`, Japanese `ja`, Korean `ko`, Macedonian `mk`, Malay `ms`, Norwegian (Bokmål) `nb`, Persian `fa`, Polish `pl`, Portuguese `pt`, Romanian `ro`, Russian `ru`, Slovak `sk`, Spanish `es`, Swedish `sv`, Thai `th`, Turkish `tr`, Ukrainian `uk`, Urdu `ur`, Vietnamese `vi`.
- Regional codes: Spanish `es` (Mexican, `es-MX`) / `es-ES`; Portuguese `pt` (Brazilian, `pt-BR`) / `pt-PT`; Arabic `ar` (Egyptian, `ar-EG`) / `ar-AE`, `ar-SA`.
- `format=true` (text formatting) works in Arabic, Chinese (Mandarin), English, French, German, Japanese, Portuguese, Russian, Spanish, Swedish, Vietnamese; it follows the `language` code, so pass both. In other languages it has no effect.
- Option fields should precede `file` in the multipart body; fields sent after `file` may be ignored.
- Redaction: a tag is `[TYPE_N]` and the same value keeps its number. Tags replace values in `text`, `words`, `channels`. `show_redacted_text=true` is REST only. Streaming sends no interim results while `redact` is set; chunk-final and utterance-final events arrive redacted. If redaction cannot run the request fails instead of returning the unredacted transcript (`503` on REST, `error` event on WebSocket). `pii` leaves card details, bank account numbers, and routing numbers in the transcript; add `pci`, `bank_account`, and `routing_number`. Tuned for English, Spanish, French, German, and Portuguese; costs $0.05 per hour of audio on top of transcription.
- Opus streaming (`encoding=opus`, ~4 KB/s vs 48 KB/s PCM16 at 24 kHz): send exactly one raw Opus packet per binary frame (never concatenate or split); omit `sample_rate`; mono only; raw packets not containers (use the batch endpoint for Ogg-Opus/WebM files). An undecodable frame produces an `error` event and closes the session; misframed packets often decode as noise.
- Multichannel streaming: `transcript.created` is sent once; `transcript.partial` has 0-based `channel_index`; `transcript.done` is sent once per channel; `Finalize` without `channel` finalizes all channels. Chunk sizes should cover all channels (stereo PCM16 at 16 kHz, 100 ms = 6,400 bytes).
- Smart Turn: model evaluates at each VAD silence boundary; below threshold the event is demoted to chunk final. `end_of_turn_confidence` (0.0–1.0) is included on every `transcript.partial` when enabled and is `0.0` during active speech. Without `smart_turn_timeout` the model has unlimited control.
- Streaming tips: use 16 kHz PCM; enable `interim_results`; add `format=true` with `language`; send 100 ms chunks (3,200 bytes at 16 kHz PCM16); `encoding=opus` for bandwidth-constrained clients; wait for `transcript.created` before sending audio.
- Use cases: live captions, voice assistants, call centers, accessibility, voice commands.
- xAI Grok STT API (`api.x.ai/v1/stt`); distinct from OpenAI Whisper/transcription (openai-realtime-audio) and Gemini audio understanding (google-gemini-api).
- Source inconsistency: the source page writes the finalize message type as `finalize` in the client message list and as `Finalize` in its examples and multichannel notes; the API reference (https://docs.grok.com/developers/rest-api-reference/inference/voice, retrieved 2026-12-07) states that the server "Accepts `finalize` or `Finalize` as the type value", so both forms work.
- Source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-text (retrieved 2026-12-07)

## Related

- [Voice overview](./voice-overview.md)
- [Text to speech](./text-to-speech.md)
