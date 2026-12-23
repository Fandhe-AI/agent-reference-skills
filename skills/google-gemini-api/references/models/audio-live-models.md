---
source: https://aistudio.google.com/docs/models/gemini-3.8-flash-tts
---

# TTS / native audio / Live / transcribe model cards

Aggregated model cards for text-to-speech, Live API (native audio), live translation and speech-to-text models. One section per source page.

## Signature / Usage

Explicit raw-PCM output on Gemini 3.8 TTS (Interactions API `response_format`, from the migration guide on the 3.8 TTS cards):

Adapted (not in the official docs): the official page gives this object inline in a sentence, not as a code block.

```json
{"response_format": {"type": "audio", "mime_type": "audio/l16"}}
```

In `generateContent` the corresponding enum values are `AUDIO_L16`, `AUDIO_MULAW`, `AUDIO_ALAW` (default for Gemini 3.8 TTS unary requests is `audio/wav` / `AUDIO_WAV`).

## Options / Props

| Model code | Inputs / Outputs | Input / output token limit | Status | Latest update |
| --- | --- | --- | --- | --- |
| `gemini-3.8-flash-tts` | Text / Audio | 8,192 / 16,384 (Gemini API serving limit) | No label on the card | September 2026 |
| `gemini-3.8-flash-lite-tts` | Text / Audio | 8,192 / 16,384 (Gemini API serving limit) | No label on the card | September 2026 |
| `gemini-3.1-flash-tts-preview` | Text / Audio | 8,192 / 16,384 | Shuts down January 30, 2027 at 9:00 AM PT; migrate to 3.8 TTS | April 2026 |
| `gemini-2.5-flash-preview-tts` | Text / Audio | 8,192 / 16,384 | Shuts down January 30, 2027 at 9:00 AM PT; migrate to 3.8 TTS | December 2025 |
| `gemini-2.5-pro-preview-tts` | Text / Audio | 8,192 / 16,384 | Shuts down January 30, 2027 at 9:00 AM PT; migrate to 3.8 TTS | December 2025 |
| `gemini-2.5-flash-native-audio-preview-12-2025` | Audio, video, text / Audio and text | 131,072 / 8,192 | Preview; shuts down March 31, 2027 (deprecations page) | September 2025 |
| `gemini-3.1-flash-live-preview` | Text, images, audio / Text and audio | 131,072 / 65,536 | Preview (legacy); no shutdown date announced | March 2026 |
| `gemini-live-1` | Text, images, audio, video / Text (transcripts) and audio | 131,072 / 65,536 | Stable (GA December 16, 2026); Live Interactions API and `BidiGenerateContent` | December 2026 |
| `gemini-live-duplex-1` | Streaming 16 kHz PCM audio (or WebRTC Opus RTP) and 1 FPS JPEG video (or WebRTC video track), optional create-time silent history seeding / Continuous 24 kHz PCM audio (or WebRTC Opus RTP) and streaming user and model transcripts | None given; context is managed by server-side compaction | Released on `v1beta`; Live Interactions API only | December 2026 |
| `gemini-transcribe-1` (unary) | Audio (up to 8 hours, also with word-level timestamps; 15 minutes with speaker diarization) / Text, Word annotations (timestamps and speaker labels) | 1,048,576 / 262,144 | Stable | December 2026 |
| `gemini-transcribe-live-1` (Live API) | Streaming audio (raw 16-bit PCM, including 8 kHz and 16 kHz), up to 10 minutes per session / Streaming text transcripts (interim and finalized) | 32,768 / 8,192 | Stable | December 2026 |
| `gemini-4-live` | Text, images, audio, video / Text and audio | 131,072 / 65,536 | Stable (GA December 2, 2026) | December 2026 |
| `gemini-4-live-translate` | Audio (speech) / Audio (translated speech) and Text (transcript) | 16,384 / 32,768; session up to 60 minutes; client inactivity timeout 120 seconds | Stable (GA December 2, 2026); Live API (WebSocket) only | December 2026 |
| `gemini-3.8-live` | Text, images, audio / Text and audio | 131,072 / 65,536 | Stable | September 2026 |
| `gemini-3.8-live-extended-thinking` | Text, images, audio / Text and audio | 131,072 / 65,536 | Stable | September 2026 |
| `gemini-3.5-live-translate-preview` | Audio (speech) / Audio (translated speech) and Text (transcript) | 131,072 / 65,536 | Preview | June 2026 |
| `gemini-3.5-transcribe` (unary) / `gemini-3.5-transcribe-live` (Live API) | Audio (up to 1 hour) / Text, Word annotations | No token limits given; unary audio up to 1 hour (30 minutes with diarization or word timestamps) | No label on the card (its Versions row names both IDs); superseded by `gemini-transcribe-1` / `gemini-transcribe-live-1` | August 2026 |

TTS selection (card table): Flash TTS (130 languages) for maximum fidelity, acting nuance, dialects (audiobooks, studio narration, multi-speaker dialogue); Flash-Lite TTS (101 languages) for throughput, latency and cost (voice agent cascades, read-aloud, voice replication). Flash-Lite TTS is the recommended replacement for `gemini-3.1-flash-tts-preview`; both share the same API schema.

Capabilities:

| Model code | Thinking | Function calling | Search grounding | Batch API | Flex / Priority |
| --- | --- | --- | --- | --- | --- |
| `gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts` | Not supported | Not supported | Not supported | Supported | Supported / Supported |
| `gemini-3.1-flash-tts-preview`, `gemini-2.5-pro-preview-tts` | Not supported | Not supported | Not supported | Supported | Not supported |
| `gemini-2.5-flash-preview-tts` | Not supported | Not supported | Not supported | Not supported | Not supported |
| `gemini-2.5-flash-native-audio-preview-12-2025` | Supported | Supported | Supported | Not supported | Not supported |
| `gemini-3.1-flash-live-preview` | Supported | Supported | Supported | Not supported | Not supported / Not supported |
| `gemini-live-1` | Supported (configurable) | Supported | Supported | Not supported | Not supported / Not supported |
| `gemini-live-duplex-1` | low, medium, high | Supported (async) | Supported | Not supported | Not supported / Not supported |
| `gemini-4-live` | Supported (configurable) | Supported | Supported | Not supported | Not supported / Not supported |
| `gemini-4-live-translate`, `gemini-transcribe-1`, `gemini-transcribe-live-1` | Not supported | Not supported | Not supported | Not supported | Not supported / Not supported |
| `gemini-3.5-transcribe` | Not supported | Not supported | not listed | Not supported | Not supported / Not supported |
| `gemini-3.8-live` | Supported (interleaved reasoning) | Supported | Supported | Not supported | Not supported / Not supported |
| `gemini-3.8-live-extended-thinking` | Supported | Supported (Async only) | Supported | Not supported | Not supported / Not supported |
| `gemini-3.5-live-translate-preview` | Not supported | Not supported | Not supported | Not supported | Not supported |

Context caching: Supported (Implicit only) on `gemini-live-1` and `gemini-live-duplex-1`; Not supported on every other card in this file. Voice replication: Supported (Tier 3) on `gemini-live-1`; Not supported on `gemini-live-duplex-1`.

Transcribe features:

| Feature | `gemini-transcribe-1` | `gemini-transcribe-live-1` | `gemini-3.5-transcribe` / `gemini-3.5-transcribe-live` |
| --- | --- | --- | --- |
| Languages (auto-detected) | Up to 93 | 88 | 85+ |
| Audio duration | Up to 8 hours; 15 minutes with speaker diarization | 10 minutes per session | Unary up to 1 hour, 30 minutes with diarization or timestamps; live 10 minutes per session |
| Speaker diarization | Up to 8 speakers; requires `verbatim` mode | Not supported | Unary only, up to 8 speakers; attribution for 3+ speakers is experimental |
| Word-level timestamps | Supported; requires `verbatim` mode | Not supported | Unary only; degrades transcription accuracy |
| Custom vocabulary | Up to 1,000 terms; works with diarization and word timestamps | Up to 1,000 terms | Up to 1,000 terms (best results with up to 100); incompatible with diarization and timestamps |
| Smart transcription and voice editing | Supported; optional `source_text` up to 64 KiB; incompatible with diarization and timestamps | Supported; optional `source_text` up to 64 KiB, 8,192-token per-turn output cap | Supported; optional `source_text` up to 64 KiB |

## Notes

- Source: https://aistudio.google.com/docs/models/gemini-live-1 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-live-duplex-1 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-4-live (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-4-live-translate (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-transcribe-1 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-transcribe-live-1 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.8-flash-tts (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.8-flash-lite-tts (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.8-live (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.8-live-extended-thinking (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.5-live-translate-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.5-transcribe (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.1-flash-tts-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-3.1-flash-live-preview (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-2.5-flash-preview-tts (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-2.5-pro-preview-tts (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/models/gemini-2.5-flash-native-audio-preview-12-2025 (fetched 2026-12-23)
- Source: https://aistudio.google.com/docs/deprecations (fetched 2026-12-23), for shutdown dates and replacements
- The JSON snippet is Adapted: the object comes from a sentence in the 3.8 TTS migration guide, put on one line.
- `gemini-3.8-flash-tts` and `gemini-3.8-flash-lite-tts` require `v1beta`. The latest Google Gen AI SDKs use `v1` by default, so set the API version to `v1beta` when creating the client (see `../migration/api-versions.md`).
- Gemini 3.8 TTS migration from `gemini-3.1-flash-tts-preview`: input text is treated strictly as a verbatim transcript. Move sustained delivery (`style`) and speaker labels (`speaker`) into `speech_metadata` (Interactions API: an annotation with `"type": "speech_metadata"` on each text content block; generateContent: `"speech_metadata": {"speaker": "...", "style": "..."}` on each `part`). Use angle-bracket inline tags only for point-in-time vocal events (`<laugh>`, `<sigh>`, `<cough>`, `<breath>`, `<short pause>`). Every turn in a multi-speaker request must include `speaker`. Design personas with Voice design (`voice_...` ID). Unary default output is WAV (`audio/wav`) instead of raw PCM `audio/l16`; set `response_format.mime_type` to `audio/l16`, `audio/mulaw` or `audio/alaw` when headerless audio is needed. Voices: prebuilt, Extended Voice Library (`GET /v1beta/voices`), Voice design, Voice replication, Voice remixing.
- Migrating `gemini-2.5-flash-native-audio-preview-12-2025` to `gemini-3.1-flash-live-preview`: `thinkingLevel` (default `minimal`) replaces `thinkingBudget`; one `BidiGenerateContentServerContent` event can contain multiple parts; `send_client_content` is supported for mid-session turns as well as for seeding initial history (`initial_history_in_client_content`); turn coverage defaults to `TURN_INCLUDES_AUDIO_ACTIVITY_AND_ALL_VIDEO`; async function calling, proactive audio and affective dialogue not supported.
- Migrating `gemini-3.1-flash-live-preview` to `gemini-3.8-live`: omit `thinking_level` / `thinking_config`; async function calling (`behavior: NON_BLOCKING`) is the default, `BLOCKING` available, scheduling `SILENT` / `WHEN_IDLE` / `INTERRUPT` supported; `send_client_content` is supported for the whole session and `turn_complete=true` unconditionally interrupts generation; proactive audio permanently enabled (`proactive_audio: false` returns an error); affective dialogue removed (`enable_affective_dialog`); set `speech_config.language_code` to keep a non-US English accent; audio is the only supported response modality (enable output audio transcription for text).
- `gemini-3.8-live-extended-thinking`: `turnComplete: true` no longer indicates the model is idle; monitor `interaction_status` (`IN_PROGRESS` / `IDLE`); only `NON_BLOCKING` function calls (blocking returns an error) and no function scheduling; set `thinking_config` `thinking_level` `low`, `medium` or `high` (`MINIMAL` not supported).
- The Gemini 3.8 Live card spells the scheduling value `INTERRUPTED`; the Live API tools guide uses `INTERRUPT`, so this page uses `INTERRUPT`.
- Shutdown dates: `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts` and `gemini-2.5-pro-preview-tts` shut down on January 30, 2027 (replacements: `gemini-3.8-flash-tts` or `gemini-3.8-flash-lite-tts`); `gemini-2.5-flash-native-audio-preview-12-2025` shuts down on March 31, 2027 (replacement: `gemini-live-1`). `gemini-3.1-flash-live-preview` (released March 11, 2026) has no shutdown date announced (replacement: `gemini-live-1`).
- The Live API is `v1beta` only (API versions page).
- `gemini-2.5-flash-preview-tts`: the card marks the Batch API as not supported, while the pricing page (fetched 2026-12-23) lists Batch prices for it. The table above follows the card.
- Supported-language tables are on the 3.8 TTS and Transcribe cards and not reproduced here.
- Distance: Gemini Live / TTS differ from the Realtime API and TTS in openai-realtime-audio.
- Gemini Live 1 (`gemini-live-1`): the recommended production Live model, on the Live Interactions API (WebRTC and WebSocket) and `BidiGenerateContent`. Fast default mode (omit `thinking_level` or set `minimal`), configurable reasoning (`low`, `medium`, `high`), more than 70 languages and over 2,000 preset voices. Live Interactions sessions require `"store": false`.
- Migrating to `gemini-live-1` from `gemini-4-live`, `gemini-3.8-live` or `gemini-3.8-live-extended-thinking`: replace the model string and pick a thinking level. On `BidiGenerateContent` it does not support seeding conversation history (`setup.history_config` or `role: "model"` turns); use Live Interactions silent seeding (`input_mode: "silent"`) or stay on `gemini-4-live`. Media by File API URI is not supported; send it inline (base64). Live Interactions silent seeding is create-time only, and `previous_interaction_id` chaining is not supported. A disconnected session is evicted after 1 hour with no connected client.
- Gemini Live Duplex 1 (`gemini-live-duplex-1`): full-duplex audio-visual model, optimized for English with preset voices. Requires `"store": false`; idle or detached sessions end after the 60-second `session_idle_timeout`, so stream zero-PCM silence over direct WebSockets or use WebRTC. Not for always-on applications (it listens continuously and can capture bystanders). See `../live-realtime/duplex.md`.
- The deprecations page names `gemini-live-1` as the replacement for `gemini-3.8-live`, `gemini-3.8-live-extended-thinking`, `gemini-3.1-flash-live-preview` and `gemini-2.5-flash-native-audio-preview-12-2025`; `gemini-transcribe-1` / `gemini-transcribe-live-1` for `gemini-3.5-transcribe` / `gemini-3.5-transcribe-live`; and `gemini-4-live-translate` for `gemini-3.5-live-translate-preview`. The Gemini 3.1 Flash Live card itself still recommends `gemini-3.8-live` or `gemini-3.8-live-extended-thinking`; this page follows the deprecations page.
- Gemini 4 Live (`gemini-4-live`): unified real-time audio model on the Live API. Fast default mode (omit `thinking_level` or set `MINIMAL`) cuts Time to First Audio by over 3x versus Gemini 3.8 Live and supports `NON_BLOCKING` and `BLOCKING` function calls and function response scheduling; deeper thinking mode (`thinking_level` `LOW`, `MEDIUM`, `HIGH`) requires `NON_BLOCKING` function declarations and `server_content.interaction_status` tracking, and does not support `BLOCKING` calls or scheduling. Adds the extended voice library (over 2,000 preset voices), voice replication for Tier 3 projects (designed voices are not supported), Proactive Video, `send_context_update` mid-session instruction and tool updates, and upgraded telephony VAD. It remains available with no announced shutdown date for existing `BidiGenerateContent` integrations; the card recommends `gemini-live-1` for production. `thinking_budget` and `XHIGH` are not supported.
- Gemini 4 Live Translate (`gemini-4-live-translate`): real-time speech-to-speech translation across more than 70 languages (4,900+ language pairs). Audio input only, over `BidiGenerateContent` / `BidiGenerateContentConstrained`; `generateContent`, `streamGenerateContent` and the Interactions API return `400`. Instant voice replication is the default; a preset voice from the extended voice library can be set in `speechConfig`; voices created via the Voices API are not supported. The server sends `GoAway` about 50 seconds before the 60-minute limit; the inactivity timeout closes the socket with `1008` and no `GoAway`.

## Related

- [Models](./models-catalog.md)
- [Gemini 2.5 / 2.0 model cards](./gemini-2-models.md)
- [Nano Banana / Imagen / Veo / Omni model cards](./image-video-models.md)
