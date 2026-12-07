---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# POST /v1/stt

Transcribe an audio file to text.

## Signature / Usage

```
POST /v1/stt
```

Response example:

```json
{
  "text": "The balance is $167,983.15. That is $23.4 kilograms.",
  "language": "en",
  "duration": 8.4,
  "words": [
    {
      "text": "The",
      "start": 0,
      "end": 0.24
    },
    {
      "text": "balance",
      "start": 0.24,
      "end": 0.64
    },
    {
      "text": "is",
      "start": 0.64,
      "end": 0.88
    },
    {
      "text": "$167,983.15.",
      "start": 0.88,
      "end": 4.8
    },
    {
      "text": "That",
      "start": 6.16,
      "end": 6.48
    },
    {
      "text": "is",
      "start": 6.48,
      "end": 6.64
    },
    {
      "text": "$23.4",
      "start": 6.64,
      "end": 7.52
    },
    {
      "text": "kilograms.",
      "start": 7.76,
      "end": 8.4
    }
  ]
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `file` | string | — | Audio file to transcribe. Maximum size: 500 MB. Supported container formats (auto-detected): `wav`, `mp3`, `ogg`, `opus`, `flac`, `aac`, `mp4`, `m4a`, `mkv` (MP3/AAC/FLAC codecs only), `webm`, `avi`, `mov`. Supported raw formats (requires `audio_format` and `sample_rate`): `pcm`, `mulaw`, `alaw`. Must be the last field in the multipart form. |
| `url` | string | — | URL of an audio file to download and transcribe (server-side). Either `file` or `url` must be provided. |
| `audio_format` | "pcm" \| "mulaw" \| "alaw" \| "wav" \| "mp3" \| "ogg" \| "opus" \| "flac" \| "aac" \| "mp4" \| "m4a" \| "mkv" \| "webm" \| "avi" \| "mov" | — | Audio format hint. **Only required for raw/headerless formats** (`pcm`, `mulaw`, `alaw`). For container formats (MP3, WAV, OGG, etc.) the server auto-detects the format from the file header — do not set this field. |
| `sample_rate` | "8000" \| "16000" \| "22050" \| "24000" \| "44100" \| "48000" | — | Audio sample rate in Hz. **Required when `audio_format` is a raw format** (`pcm`, `mulaw`, `alaw`). Ignored for container formats. Either `sample_rate` or `sample_rate_hertz` may be used. |
| `language` | string | — | Language code for the audio (e.g. `en`, `fr`, `de`, `ja`). Biases transcription toward that language. When set together with `format=true`, enables Inverse Text Normalization — spoken-form numbers, currencies, and units are converted to their written form. Formatting is available for `ar`, `de`, `en`, `es`, `fr`, `ja`, `pt`, `ru`, `sv`, `vi`, and `zh`. |
| `format` | "true" \| "false" | — | When `true`, enables text formatting. Requires `language` to be set. |
| `multichannel` | "true" \| "false" | — | When `true`, enables per-channel transcription. Each audio channel is transcribed independently and results are returned in the `channels` array. |
| `channels` | integer | — | Number of audio channels. Required for multichannel raw audio (min 2, max 8). For container formats, the channel count is auto-detected from the file header. |
| `diarize` | "true" \| "false" | — | When `true`, enables speaker diarization. Each word in the response includes a `speaker` field (integer) identifying the detected speaker. |
| `keyterm` | array\<string> | — | Key terms to bias transcription toward (e.g. product names, proper nouns). Repeat the field for each term (e.g. `keyterm=Understand+The+Universe`). Max 100 terms, each up to 50 characters. |
| `filler_words` | "true" \| "false" | — | When `true`, filler words (e.g. "uh", "um", "er") are included in the transcript. When `false` (default), filler words are automatically removed from the transcript text and the `words` array. |
| `vad_threshold` | number | — | Speech-probability threshold for the voice-activity gate (0.0–1.0). Audio segments scoring below the threshold are treated as non-speech and skipped for transcription. Lower values transcribe quieter or noisier speech (e.g. narrowband telephony) but may produce spurious text for background noise; `0` disables the gate entirely. Default: `0.5`. |
| `redact` | array\<string> | — | Types of sensitive data to replace with tags such as `[NAME_1]`: `pii`, `pci`, `phi`, or a single type such as `ssn`. Repeat the field for each value. |
| `show_redacted_text` | "true" \| "false" | — | When `true`, each redacted word in the response includes a `redacted_text` field with the original words. Only applies with `redact`. |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `text` | string | required | Full transcript text. For multichannel requests, this is a merged transcript across all channels (words interleaved by timestamp). |
| `language` | string | required | Detected language as a BCP-47 code (e.g. `en`, `es-mx`). |
| `duration` | number | required | Audio duration in seconds (rounded to 3 decimal places). |
| `words` | array\<object> | — | Word-level segments with timestamps. Omitted when empty. |
| `words[].text` | string | required | The word text. |
| `words[].start` | number | required | Word start time in seconds (3 d.p.). |
| `words[].end` | number | required | Word end time in seconds (3 d.p.). |
| `words[].speaker` | integer | — | Speaker index (0-based). Only present when `diarize=true`. |
| `words[].redacted_text` | string | — | The original words a redaction tag replaced. Only present when `show_redacted_text=true`. |
| `channels` | array\<object> | — | Per-channel transcripts. Only present when `multichannel=true`. Omitted for single-channel audio. |
| `channels[].index` | integer | required | Zero-based channel index in the source audio. |
| `channels[].language` | string | — | Detected language as a BCP-47 code for this channel (e.g. `en`, `es-mx`). |
| `channels[].text` | string | required | Full transcript text for this channel. |
| `channels[].words` | array\<object> | — | Word-level segments with timestamps for this channel. |
| `channels[].words[].text` | string | required | The word text. |
| `channels[].words[].start` | number | required | Word start time in seconds (3 d.p.). |
| `channels[].words[].end` | number | required | Word end time in seconds (3 d.p.). |
| `channels[].words[].speaker` | integer | — | Speaker index (0-based). Only present when `diarize=true`. |
| `channels[].words[].redacted_text` | string | — | The original words a redaction tag replaced. Only present when `show_redacted_text=true`. |

## Notes

- The request is a multipart form (`file` must be the last field). The official page provides no curl example for this endpoint.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)
- See also: tts-create.md (https://docs.grok.com/developers/rest-api-reference/inference/voice)

## Related

- [stt-streaming-websocket.md](./stt-streaming-websocket.md)
