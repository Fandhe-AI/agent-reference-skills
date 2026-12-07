---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# Text to speech - Streaming (WebSocket)

Bidirectional streaming text-to-speech via WebSocket. Send text incrementally and receive audio chunks in real time. Shares the `/v1/tts` path with the batch POST endpoint — a GET with `Upgrade: websocket` activates streaming mode. Configuration is done via query parameters at connection time. Supports multi-utterance: after `audio.done`, send another stream of `text.delta` messages on the same connection.

## Signature / Usage

WebSocket endpoint:

```
wss://api.x.ai/v1/tts
```

Message flow (Example Message Flow in the official page):

```
text.delta
text.delta
text.done
audio.delta
audio.delta
audio.delta
audio.done
```

## Options / Props

### Query Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `voice` | string | optional, default: eve | Voice identifier. Use a built-in voice from `GET /v1/tts/voices` (e.g. `eve`, `ara`) or a custom voice ID. |
| `language` | string | required | BCP-47 language code (e.g. `en`, `zh`, `pt-BR`) or `auto` for automatic language detection. Case-insensitive. |
| `codec` | string | optional, default: mp3 | Audio codec for the output. |
| `sample_rate` | integer | optional, default: 24000 | Sample rate in Hz. |
| `bit_rate` | integer | optional, default: 128000 | Bit rate in bps. Only applies when `codec` is `mp3`. |
| `optimize_streaming_latency` | integer | optional, default: 0 | Latency optimization level. `0` (default): No optimization — best audio quality. `1`: Reduced first-chunk size for lower time-to-first-audio, with minor quality tradeoff at chunk boundaries. |
| `speed` | number | optional, default: 1.0 | Speech speed multiplier. `1.0` is normal speed. Values below `1.0` slow down speech, values above `1.0` speed it up. Range: `0.7` to `1.5`. |
| `text_normalization` | boolean | optional, default: false | Enable text normalization before synthesis. When enabled, the model normalizes written-form text (e.g. numbers, abbreviations, symbols) into spoken-form before generating audio. |
| `with_timestamps` | boolean | optional, default: false | Return per-character timing metadata on each `audio.delta` event. When `true`, every `audio.delta` carries `audio_timestamps`. |

### Client Messages

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `text.delta` | — | — | Send a chunk of text to be synthesized. Text is processed incrementally — audio generation begins as soon as enough text is buffered. Individual deltas are capped at 60,000 characters. |
| `text.done` | — | — | Signal that all text for this utterance has been sent. The server will finish generating audio and send `audio.done`. After receiving `audio.done`, you can start a new utterance with another `text.delta`. |

### Server Messages

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `audio.delta` | — | — | A chunk of base64-encoded audio data. Decode and append to your audio buffer or pipe directly to playback. The format matches the `codec` and `sample_rate` specified in the query parameters. When the connection was opened with `with_timestamps=true`, the event also carries `audio_timestamps` and `audio_duration` for the characters that fall inside this chunk. |
| `audio.done` | — | — | Audio generation for this utterance is complete. The connection remains open for multi-utterance — send another `text.delta` to start a new synthesis, or close the connection. |
| `error` | — | — | An error occurred during synthesis. The connection may be closed after this message. |

## Notes

- Source inconsistency: the REST API reference (https://docs.grok.com/developers/rest-api-reference/inference/voice, retrieved 2026-12-07) lists `optimize_streaming_latency` values `0` and `1` only (as strings for `POST /v1/tts`, as an integer for the streaming WebSocket), while the text-to-speech guides (https://docs.grok.com/developers/model-capabilities/audio/text-to-speech, retrieved 2026-12-07) also describe `2` (lowest time-to-first-audio). Use `0` or `1` if you need a value both sources document.
- Full schemas and examples are published as a separate document at `https://docs.grok.com/tts-streaming.ws.json` (linked from the official page as `/tts-streaming.ws.json`); it is not reproduced here.
- In the message-flow block, the first three lines are client messages and the last four are server messages (per the official `(client)` / `(server)` annotations).
- Base URL `wss://api.x.ai/v1/tts`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [tts-create.md](./tts-create.md)
- [tts-voices-list.md](./tts-voices-list.md)
