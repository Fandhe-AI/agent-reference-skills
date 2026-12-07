---
source: https://docs.grok.com/developers/rest-api-reference/inference/voice
---

# POST /v1/tts

Convert text into speech audio.

## Signature / Usage

```
POST /v1/tts
```

```bash
tmpfile=$(mktemp /tmp/tts-output-XXXXXX.mp3)
trap 'rm -f "$tmpfile"' EXIT

http_code=$(curl -s -o "$tmpfile" -w "%{http_code}" \
  https://api.x.ai/v1/tts \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "text": "Hello, this is a text-to-speech test from SpaceXSI.",
    "voice_id": "eve",
    "language": "en"
  }')

if [ "$http_code" -ge 200 ] && [ "$http_code" -lt 300 ]; then
  file_size=$(wc -c < "$tmpfile" | tr -d ' ')
  echo "{\"status\": $http_code, \"audio_bytes\": $file_size}"
else
  cat "$tmpfile"
  exit 1
fi
```

By default the response body is the raw audio bytes (the request above writes them to a file). When the request sets `with_timestamps` to `true`, the response is `application/json`, as in this example:

```json
{
  "audio": "<base64-encoded MP3>",
  "content_type": "audio/mpeg",
  "duration": 0.92,
  "audio_timestamps": {
    "graph_chars": [
      "H",
      "e",
      "l",
      "l",
      "o",
      " ",
      "w",
      "o",
      "r",
      "l",
      "d",
      "."
    ],
    "graph_times": [
      {
        "start": 0,
        "end": 0.06
      },
      {
        "start": 0.06,
        "end": 0.12
      },
      {
        "start": 0.12,
        "end": 0.18
      },
      {
        "start": 0.18,
        "end": 0.24
      },
      {
        "start": 0.24,
        "end": 0.34
      },
      {
        "start": 0.34,
        "end": 0.4
      },
      {
        "start": 0.4,
        "end": 0.48
      },
      {
        "start": 0.48,
        "end": 0.54
      },
      {
        "start": 0.54,
        "end": 0.62
      },
      {
        "start": 0.62,
        "end": 0.68
      },
      {
        "start": 0.68,
        "end": 0.78
      },
      {
        "start": 0.78,
        "end": 0.92
      }
    ]
  }
}
```

## Options / Props

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `text` | string | required | The text to convert to speech. Maximum 60,000 characters. Supports inline speech tags for expressive output: `[pause]`, `[long-pause]`, `[hum-tune]`, `[laugh]`, `[chuckle]`, `[giggle]`, `[cry]`, `[tsk]`, `[tongue-click]`, `[lip-smack]`, `[breath]`, `[inhale]`, `[exhale]`, `[sigh]`. Also supports wrapping tags for style control: `<soft>`, `<whisper>`, `<loud>`, `<build-intensity>`, `<decrease-intensity>`, `<higher-pitch>`, `<lower-pitch>`, `<slow>`, `<fast>`, `<sing-song>`, `<singing>`, `<emphasis>`. |
| `voice_id` | string | — | Voice identifier. Use a built-in voice from `GET /v1/tts/voices` (e.g. `eve`, `ara`) or a custom voice ID. Defaults to `eve` when omitted. |
| `output_format` | object | — | — |
| `output_format.codec` | "mp3" \| "wav" \| "pcm" \| "mulaw" \| "alaw" | required | Audio codec. |
| `output_format.sample_rate` | integer \| null | — | Sample rate in Hz. Supported values: 8000, 16000, 22050, 24000, 44100, 48000. Defaults to 24000. |
| `output_format.bit_rate` | integer \| null | — | Bit rate in bps. Applies to MP3 codec only. Supported values: 32000, 64000, 96000, 128000, 192000. Defaults to 128000. |
| `language` | string | required | BCP-47 language code (e.g. `en`, `zh`, `pt-BR`) or `auto` for automatic language detection. Case-insensitive. Supported values: `auto`, `en`, `ar-EG`, `ar-SA`, `ar-AE`, `bn`, `zh`, `fr`, `de`, `hi`, `id`, `it`, `ja`, `ko`, `pt-BR`, `pt-PT`, `ru`, `es-MX`, `es-ES`, `tr`, `vi`. Additional languages may work with varying accuracy. |
| `optimize_streaming_latency` | "0" \| "1" | — | Latency optimization level for streaming synthesis. `0` (default): No optimization — best audio quality. `1`: Reduced first-chunk size for lower time-to-first-audio, with minor quality tradeoff at chunk boundaries. |
| `text_normalization` | boolean | — | Enable text normalization before synthesis. When enabled, the model normalizes written-form text (e.g. numbers, abbreviations, symbols) into spoken-form before generating audio. |
| `with_timestamps` | boolean | — | Return per-character timing metadata alongside the audio. When `true`, the response is `application/json` containing base64-encoded audio plus `audio_timestamps`. |
| `speed` | number | — | Speech speed multiplier. `1.0` is normal speed. Values below `1.0` slow down speech, values above `1.0` speed it up. Defaults to `1.0` when omitted. |
| `replace` | object | — | Map of phrases to spoken substitutions applied before synthesis, e.g. `{"Acme Mobile": "Acme Mobull"}`. Fixes pronunciation without changing the text you send or the characters you are billed for. A value may be a respelling or IPA phonetics written between forward slashes, e.g. `{"nginx": "/ˈɛndʒɪn ˈɛks/"}` to have it spoken as "engine X"; the slashes are a readability convention and are never spoken. Matching is case-insensitive and requires whole-word boundaries; the longest match wins. Keys may contain only letters, digits, apostrophes and spaces. Up to 200 entries, keys up to 100 characters and values up to 128 characters. |

### Response Body

The JSON body below is returned only when `with_timestamps` is `true`; otherwise the body is the raw audio bytes.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `audio` | string | required | Base64-encoded audio bytes in the requested codec. |
| `content_type` | string | required | MIME type of the decoded audio (e.g. `audio/mpeg`, `audio/wav`). |
| `duration` | number | required | Total audio duration in seconds. |
| `audio_timestamps` | object | — | Per-character timings produced when `with_timestamps` is `true`. |
| `audio_timestamps.graph_chars` | array\<string> | required | Each character of the original input text, in order. |
| `audio_timestamps.graph_times` | array\<object> | required | Start/end seconds for each entry in `graph_chars`. |
| `audio_timestamps.graph_times[].start` | number | required | Start time in seconds, measured from the beginning of the synthesized audio. |
| `audio_timestamps.graph_times[].end` | number | required | End time in seconds, measured from the beginning of the synthesized audio. |

## Notes

- The official reference shows the JSON response without stating its condition; per the `with_timestamps` field description here and the text-to-speech guide (https://docs.grok.com/developers/model-capabilities/audio/text-to-speech, retrieved 2026-12-07), the default response is raw audio bytes and the JSON envelope is returned only with `with_timestamps: true`.
- Source inconsistency: the REST API reference (https://docs.grok.com/developers/rest-api-reference/inference/voice, retrieved 2026-12-07) lists `optimize_streaming_latency` values `0` and `1` only (as strings for `POST /v1/tts`, as an integer for the streaming WebSocket), while the text-to-speech guides (https://docs.grok.com/developers/model-capabilities/audio/text-to-speech, retrieved 2026-12-07) also describe `2` (lowest time-to-first-audio). Use `0` or `1` if you need a value both sources document.
- Source inconsistency: this reference documents `graph_times` as `array<object>` with `start` / `end` fields, while the text-to-speech guide (https://docs.grok.com/developers/model-capabilities/audio/text-to-speech, retrieved 2026-12-07) describes it as `number[][]` (`[start, end]` pairs) and unpacks each entry as a pair in its examples (see [text-to-speech](../media/text-to-speech.md)). Handle both shapes until the docs agree.
- The official page also shows JavaScript and Python (without SDK) examples; only the curl example is kept here.
- Base URL `https://api.x.ai`; this is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference/voice (retrieved 2026-12-07)

## Related

- [tts-streaming-websocket.md](./tts-streaming-websocket.md)
- [tts-voices-list.md](./tts-voices-list.md)
- [custom-voices-create.md](./custom-voices-create.md)
