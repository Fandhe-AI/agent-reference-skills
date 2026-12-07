---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# Speech to text - Streaming (WebSocket)

Real-time streaming speech-to-text via WebSocket. Stream raw audio as binary frames and receive JSON transcript events as the audio is processed. Configuration is done via query parameters at connection time. The default is grok-voice-transcribe-2.0.

## Signature / Usage

WebSocket endpoint:

```
wss://api.x.ai/v1/stt
```

Message flow (Example Message Flow in the official page):

```
transcript.created
Binary frame (audio)
Binary frame (audio)
transcript.partial
Binary frame (audio)
transcript.partial
Binary frame (audio)
transcript.partial
audio.done
transcript.done
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `sample_rate` | integer | optional, default: 16000 | Audio sample rate in Hz. Supported values: `8000`, `16000`, `22050`, `24000`, `44100`, `48000`. Ignored with `encoding=opus` — Opus packets are sample-rate-agnostic. |
| `encoding` | string | optional, default: pcm | Audio encoding format. `pcm` — signed 16-bit little-endian (2 bytes/sample). `mulaw` — G.711 µ-law (1 byte/sample). `alaw` — G.711 A-law (1 byte/sample). `opus` — raw Opus packets, one packet per binary WebSocket frame, mono only. |
| `interim_results` | boolean | optional, default: false | When `true`, the server emits partial transcript events (`is_final=false`) approximately every 500 ms while audio is being processed. When `false` (default), only finalized results are sent. |
| `endpointing` | integer | optional, default: 400 | Silence duration in milliseconds before the server fires a `speech_final=true` event, indicating the speaker stopped talking. Range: 0–5000. Set to `0` for no delay (fire on any VAD silence boundary). Default: 400ms. |
| `language` | string | optional, default: (empty) | Language code (e.g. `en`, `fr`, `de`, `ja`). Biases transcription toward that language and selects the formatting rules for `format=true`. See Supported Languages on the Speech to Text page. |
| `format` | boolean | optional, default: false | When `true`, enables Inverse Text Normalization — spoken-form numbers, currencies, and units are converted to their written form. Requires `language`; available for `ar`, `de`, `en`, `es`, `fr`, `ja`, `pt`, `ru`, `sv`, `vi`, and `zh`. |
| `model` | string | optional, default: grok-voice-transcribe-2.0 | `grok-voice-transcribe-2.0` (default). |
| `multichannel` | boolean | optional, default: false | When `true`, enables per-channel transcription for interleaved multichannel audio. Requires `channels` to be set to ≥ 2. Not supported with `encoding=opus`. |
| `channels` | integer | optional, default: 1 | Number of interleaved audio channels. Required when `multichannel=true`. Min: 2, Max: 8. |
| `diarize` | boolean | optional, default: false | When `true`, enables speaker diarization. Words in `transcript.partial` and `transcript.done` events include a `speaker` field (integer) identifying the detected speaker. |
| `keyterm` | string (repeatable) | optional | A key term to bias transcription toward (e.g. product names, proper nouns). Repeat the parameter for each term (e.g. `keyterm=Understand+The+Universe`). Max 100 terms, each up to 50 characters. |
| `filler_words` | boolean | optional, default: false | When `true`, filler words (e.g. `uh`, `um`, `er`) are included in the transcript. When `false` (default), filler words are automatically removed from the transcript text and the `words` array. |
| `smart_turn` | number | optional | Enable Smart Turn end-of-turn detection. Set to a confidence threshold between `0.0` and `1.0`. When the model's end-of-turn probability exceeds this threshold at a VAD silence boundary, `speech_final` fires immediately. When confidence is below the threshold, `speech_final` is suppressed and the event is demoted to `chunk_final`. Every `transcript.partial` event includes an `end_of_turn_confidence` field (0.0–1.0) when Smart Turn is enabled. Example: `smart_turn=0.7`. |
| `smart_turn_timeout` | integer | optional | Maximum silence duration in milliseconds before forcing `speech_final`, even when the Smart Turn model predicts the speaker hasn't finished. Acts as a safety net to prevent sessions from hanging during extended silence. Only applies when `smart_turn` is enabled. Range: 1–5000. Example: `smart_turn_timeout=3000`. |
| `vad_threshold` | number | optional, default: 0.08 | Speech-probability threshold for the voice-activity gate (0.0–1.0). Audio in chunks scoring below the threshold is treated as non-speech and skipped for transcription. Lower values transcribe quieter or noisier speech (e.g. narrowband telephony) but may produce spurious text for background noise; `0` disables the gate entirely. Does not affect endpointing or `speech_final` timing. Default: `0.08`. |
| `redact` | string (repeatable) | optional | Types of sensitive data to replace with tags such as `[NAME_1]`: `pii`, `pci`, `phi`, or a single type such as `ssn`. Repeat the parameter for each value. Interim results are not sent when set. |

### Client Messages

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `Binary frame (audio)` | — | — | Send raw audio as binary WebSocket frames in the encoding specified by the `encoding` query parameter. Audio should be streamed in real-time-paced chunks (e.g. 100 ms at a time). No base64 encoding — send raw bytes directly. With `encoding=opus`, each binary frame must contain exactly one raw Opus packet — never concatenate packets or split one across frames. An undecodable frame sends an `error` event and closes the session. |
| `finalize` | — | — | Force the current utterance to finalize as `speech_final` immediately, without waiting for VAD endpointing or Smart Turn. The session stays open so you can continue streaming audio. Accepts `finalize` or `Finalize` as the type value. When `multichannel=true`, optional `channel` (0-based) limits the finalize to that channel; omit `channel` to finalize every channel. |
| `audio.done` | — | — | Signal that all audio has been sent. The server flushes any remaining buffered audio, emits final transcript events, and sends a `transcript.done` event. The connection closes after `transcript.done`. |

### Server Messages

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `transcript.created` | — | — | Sent immediately after the WebSocket connection is established and the server is ready to receive audio. **Wait for this event before sending audio** — the server needs to initialize its ASR backend. |
| `transcript.partial` | — | — | A transcript result for a portion of the audio stream. Two boolean fields convey state: interim (`is_final=false`) means text may still change, chunk final (`is_final=true`, `speech_final=false`) means the chunk is locked, and utterance final (`is_final=true`, `speech_final=true`) means the speaker stopped talking. |
| `transcript.done` | — | — | Final transcript after `audio.done`. `duration` always present. One per channel when `multichannel=true`. Connection closes after this event. |
| `error` | — | — | An error occurred during the session. Most errors (pipeline failures, stream timeouts, undecodable audio frames) close the connection. Only client message parse errors keep the connection open. |

## Notes

- Full schemas and examples are published as a separate document at `https://docs.grok.com/stt-streaming.ws.json` (linked from the official page as `/stt-streaming.ws.json`); it is not reproduced here.
- The official default for `language` is empty; it is shown here as "(empty)".
- In the message-flow block, `Binary frame (audio)` and `audio.done` are client messages; `transcript.*` are server messages (per the official `(client)` / `(server)` annotations).
- Base URL `wss://api.x.ai/v1/stt`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)
- See also: tts-streaming-websocket.md (https://docs.grok.com/developers/rest-api-reference/inference/voice)

## Related

- [stt-create.md](./stt-create.md)
