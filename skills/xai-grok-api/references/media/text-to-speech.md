---
source: https://docs.grok.com/developers/model-capabilities/audio/text-to-speech
---

# Text to Speech

Convert text into spoken audio with a single API call (`POST https://api.x.ai/v1/tts`). Supports expressive voices, inline speech tags, and output formats from high-fidelity MP3 to telephony-optimized μ-law. The response body contains raw audio bytes.

## Signature / Usage

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello! Welcome to the Text to Speech API.",
    "voice_id": "eve",
    "language": "en"
  }' \
  --output hello.mp3
```

```python
import os
import requests

response = requests.post(
    "https://api.x.ai/v1/tts",
    headers={
        "Authorization": f"Bearer {os.environ['XAI_API_KEY']}",
        "Content-Type": "application/json",
    },
    json={
        "text": "Hello! Welcome to the Text to Speech API.",
        "voice_id": "eve",
        "language": "en",
    },
)
response.raise_for_status()

with open("hello.mp3", "wb") as f:
    f.write(response.content)

print(f"Saved {len(response.content):,} bytes to hello.mp3")
```

Example with all options:

```json
{
  "text": "Hello! This is a high-fidelity text to speech example.",
  "voice_id": "ara",
  "language": "en",
  "output_format": {
    "codec": "mp3",
    "sample_rate": 44100,
    "bit_rate": 192000
  },
  "speed": 1.2
}
```

### Listing voices

```bash
curl -s https://api.x.ai/v1/tts/voices \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Custom voices

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
# Replace YOUR_VOICE_ID with your custom voice ID from the console
# or the GET /v1/custom-voices endpoint.
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello! This is my custom voice.",
    "voice_id": "YOUR_VOICE_ID",
    "language": "en"
  }' \
  --output hello.mp3
```

### Speech tags

Example text: `So I walked in and [pause] there it was. [laugh] I honestly could not believe it! <whisper>It was a secret the whole time.</whisper> Pretty cool, right?`

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
# Inline tags
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "So I walked in and [pause] there it was. [laugh] I honestly could not believe it!",
    "voice_id": "eve",
    "language": "en"
  }' \
  --output expressive.mp3

# Wrapping tags
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "I need to tell you something. <whisper>It is a secret.</whisper> Pretty cool, right?",
    "voice_id": "eve",
    "language": "en"
  }' \
  --output whisper.mp3
```

### Output formats

```json
{
  "text": "Hello, thank you for calling. How can I help you today?",
  "voice_id": "ara",
  "language": "en",
  "output_format": {
    "codec": "mulaw",
    "sample_rate": 8000
  }
}
```

### Character-level timestamps

Adapted (not in the official docs): `curl` gets `-f` so an HTTP error body is not saved as the output file.

```bash
curl -f -X POST https://api.x.ai/v1/tts \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Hello world.",
    "voice_id": "eve",
    "language": "en",
    "with_timestamps": true
  }' \
  --output response.json
```

```json
{
  "audio": "<base64-encoded audio in the requested codec>",
  "content_type": "audio/mpeg",
  "duration": 0.92,
  "audio_timestamps": {
    "graph_chars": ["H", "e", "l", "l", "o", " ", "w", "o", "r", "l", "d", "."],
    "graph_times": [
      [0.00, 0.06],
      [0.06, 0.12],
      [0.12, 0.18],
      [0.18, 0.24],
      [0.24, 0.34],
      [0.34, 0.40],
      [0.40, 0.48],
      [0.48, 0.54],
      [0.54, 0.62],
      [0.62, 0.68],
      [0.68, 0.78],
      [0.78, 0.92]
    ]
  }
}
```

### Pronunciation replacements

```python
response = requests.post(
    "https://api.x.ai/v1/tts",
    headers={"Authorization": f"Bearer {XAI_API_KEY}"},
    json={
        "text": "Welcome to Acme Mobile.",
        "voice_id": "eve",
        "language": "en",
        "replace": {"Acme Mobile": "Acme Mobull"},
    },
)
```

IPA directly in `text`:

```json
{"text": "Restart /ˈɛndʒɪn ˈɛks/ on the edge nodes."}
```

Phonetic and respelled entries sharing one map:

```python
response = requests.post(
    "https://api.x.ai/v1/tts",
    headers={"Authorization": f"Bearer {XAI_API_KEY}"},
    json={
        "text": "nginx is returning errors on the Acme Mobile edge nodes.",
        "voice_id": "eve",
        "language": "en",
        "replace": {
            "nginx": "/ˈɛndʒɪn ˈɛks/",
            "Acme Mobile": "Acme Mobull",
        },
    },
)
```

### Retry with backoff

```python
import os
import time
import requests

def generate_speech(text, language="en", voice_id="eve", max_retries=3):
    for attempt in range(max_retries):
        response = requests.post(
            "https://api.x.ai/v1/tts",
            headers={
                "Authorization": f"Bearer {os.environ['XAI_API_KEY']}",
                "Content-Type": "application/json",
            },
            json={"text": text, "language": language, "voice_id": voice_id},
        )
        if response.ok:
            return response.content
        if response.status_code in (429, 500, 503):
            wait = 2 ** attempt
            time.sleep(wait)
            continue
        response.raise_for_status()  # Non-retryable error
    raise RuntimeError("Max retries exceeded")
```

## Options / Props

### Request body

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `text` | string | ✓ | The text to convert to speech. Maximum **60,000 characters**. Supports speech tags. |
| `voice_id` | string | | Voice to use for synthesis. Defaults to `eve`. |
| `language` | string | ✓ | BCP-47 language code (e.g. `en`, `zh`, `pt-BR`) or `auto` for automatic language detection. |
| `output_format` | object | | Output format configuration. Defaults to MP3 at 24 kHz / 128 kbps. |
| `speed` | number | | Speech speed multiplier. `1.0` is normal speed. Values below `1.0` slow down speech, values above `1.0` speed it up. Range: `0.7` to `1.5`. Defaults to `1.0`. |
| `optimize_streaming_latency` | integer | | Latency optimization level for streaming synthesis. `0` (default): No optimization — best audio quality. `1`: Reduced first-chunk size for lower time-to-first-audio, with minor quality tradeoff at chunk boundaries. `2`: Further reduced first-chunk size for lowest time-to-first-audio, with more noticeable quality tradeoff at chunk boundaries. |
| `text_normalization` | boolean | | Enable text normalization before synthesis. When `true`, the model normalizes written-form text (e.g. numbers, abbreviations, symbols) into spoken-form before generating audio. Defaults to `false`. |
| `with_timestamps` | boolean | | Return character-level timing metadata alongside the audio. When `true`, the response is a JSON envelope containing base64-encoded audio plus per-character start/end times. Adds latency for the post-synthesis alignment pass. Defaults to `false`. |
| `replace` | object | | Map of phrases to spoken substitutions applied before synthesis. Values may be respellings (`{"Acme Mobile": "Acme Mobull"}`) or IPA phonetics (`{"nginx": "/ˈɛndʒɪn ˈɛks/"}`). |

### Supported languages

| Language | Language Code |
|----------|---------------|
| Auto-detect | `auto` |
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

### Codecs

| Codec | Content-Type | Best for |
|-------|-------------|----------|
| `mp3` | `audio/mpeg` | General use - wide compatibility, good compression |
| `wav` | `audio/wav` | Lossless audio - editing, post-production |
| `pcm` | `audio/pcm` | Raw audio - real-time processing pipelines |
| `mulaw` | `audio/basic` | Telephony (G.711 μ-law) |
| `alaw` | `audio/alaw` | Telephony (G.711 A-law) |

### Sample rates

| Rate | Description |
|------|-------------|
| `8000` | Narrowband - telephony |
| `16000` | Wideband - speech recognition |
| `22050` | Standard - balanced quality |
| `24000` | High quality - **default**, recommended for most use cases |
| `44100` | CD quality - media production |
| `48000` | Professional - studio-grade audio |

### Bit rates (MP3 only)

| Rate | Quality |
|------|---------|
| `32000` | Low - smallest file size |
| `64000` | Medium - good for speech |
| `96000` | Standard - balanced |
| `128000` | High - **default**, recommended |
| `192000` | Maximum - highest fidelity |

### Timestamp response fields

| Field | Type | Description |
|-------|------|-------------|
| `audio` | string | Base64-encoded audio in the requested codec. Decode and play like a normal response. |
| `content_type` | string | MIME type of the decoded audio (e.g. `audio/mpeg`, `audio/wav`). |
| `duration` | number | Total audio duration in seconds. |
| `audio_timestamps.graph_chars` | string[] | Each input character, in order, including spaces, punctuation, and speech tags. |
| `audio_timestamps.graph_times` | number[][] | Parallel array of `[start, end]` pairs in seconds. |

### `replace` map limits

| Constraint | Limit | Error (`400`) |
|---|---|---|
| Entries per map | 200 | `replace has too many entries` |
| Key length | 100 characters | `replace key "…" is too long` |
| Value length | 128 characters | `replace value for "…" is too long` |
| Key characters | letters, digits, apostrophes, spaces | `replace key "C++" may not contain punctuation or symbols` |
| Keys non-blank | — | `replace keys must not be blank` |
| Keys distinct as phrases | compared case- and whitespace-insensitively | `replace keys "ACME" and "Acme" are the same phrase; keep one` |
| Text after substitution | 240,000 characters | `` `replace` expands the text to … characters `` |

### Error handling

| Status | Meaning | Action |
|--------|---------|--------|
| `200` | Success | Audio bytes in the response body |
| `400` | Bad request | Check: text is non-empty, under 60,000 chars; codec and sample rate are valid |
| `401` | Unauthorized | API key is missing or invalid |
| `404` | Not found | Unknown `voice_id` — verify via `GET /v1/tts/voices` (built-in) or `GET /v1/custom-voices` (custom) |
| `429` | Rate limited | Back off and retry with exponential delay |
| `503` | Service unavailable | TTS service is temporarily unavailable - retry |
| `500` | Server error | Retry with exponential backoff |

### Limits

| | Unary & server-streamed (`POST /v1/tts`) | Bidirectional WebSocket (`wss://api.x.ai/v1/tts`) |
|---|---:|---|
| **Max text length** | 60,000 characters per request | No limit — individual `text.delta` messages capped at 60,000 characters each |
| **Request timeout** | 15 minutes | No timeout (connection stays open) |
| **Concurrent sessions** | — | 50 per team |
| **`replace` map** | 200 entries; keys ≤ 100 and values ≤ 128 characters | Same, per `session.update` |
| **Text after `replace`** | 240,000 characters | 240,000 characters per utterance |

## Notes

- Source inconsistency: the REST API reference (https://docs.grok.com/developers/rest-api-reference/inference/voice, retrieved 2026-12-07) lists `optimize_streaming_latency` values `0` and `1` only (as strings for `POST /v1/tts`, as an integer for the streaming WebSocket), while the text-to-speech guides (https://docs.grok.com/developers/model-capabilities/audio/text-to-speech, retrieved 2026-12-07) also describe `2` (lowest time-to-first-audio). Use `0` or `1` if you need a value both sources document.
- Source inconsistency: this guide describes `audio_timestamps.graph_times` as `number[][]` (`[start, end]` pairs) and its Python / JavaScript examples unpack each entry as a pair, while the REST API reference (https://docs.grok.com/developers/rest-api-reference/inference/voice, retrieved 2026-12-07) documents `graph_times` as `array<object>` with `start` / `end` fields and shows objects in its response example. Handle both shapes until the docs agree.
- Supported languages: 20 languages via BCP-47 codes; `auto` for detection. Case-insensitive.
- Voices: each voice has a distinct personality and all can speak every supported language; `eve` is the default; voice IDs are case-insensitive. The built-in voice roster is rendered dynamically on the official page and is not in the source text; list it with `GET /v1/tts/voices`. Voices seen in the official examples include `eve`, `ara`, `rex`, and `leo`. Custom voices can be created in the console (three-dot menu on the voice card, then "Copy Voice ID") or via the Custom Voices API.
- Speech tags: inline tags `[tag]` (e.g. `[pause]`, `[laugh]`, `[long-pause]`) produce a vocal expression at a point; wrapping tags `<tag>text</tag>` (e.g. `<whisper>`, `<slow>`, `<soft>`) change delivery of a section. The full tag catalog is interactive on the official page and is not in the source text. Tips: place inline tags where the expression would naturally occur; combine with punctuation (`"Really? [laugh] That's incredible!"`) rather than stacking tags; use `[pause]` or `[long-pause]` for timing; wrap complete phrases; styles can combine, e.g. `<slow><soft>Goodnight, sleep well.</soft></slow>`.
- Defaults for `output_format`: MP3 at 24 kHz / 128 kbps. Use `mulaw`/`alaw` at 8 kHz for telephony, `mp3` at 24 kHz for web, `wav` at 44.1+ kHz for post-production.
- Timestamps: with `with_timestamps` the response changes from raw audio bytes to a JSON envelope (`Content-Type: application/json`). `graph_chars[i]` is the character spoken in interval `graph_times[i]`. `graph_chars` mirrors the input one-for-one including spaces, punctuation, and speech tags; when one written token is spoken as several words (mostly with `text_normalization`), timing goes to the first character and the rest interpolate within that span, so step through `graph_chars` in order rather than slicing the input by index. With `replace`, `graph_chars` describes the spoken text.
- Replacements: the key is swapped for the value before synthesis; only the audio changes and billing counts the original text. Matching is case-insensitive and requires whole-word boundaries (`Acme, Mobile`, `Acme-Mobile`, `Acme Mobiles` do not match); in scripts written without spaces (Chinese, Japanese, Thai, Lao, Khmer, Burmese) matching is per character. Longest match wins when keys share a prefix. Keys match text exactly as sent. The same `replace` map is available on the Speech to Speech API and the WebSocket endpoint. The `replace` map is validated before audio is generated.
- IPA: slashes are convention, not a marker (`/ˈɛndʒɪn ˈɛks/` and `ˈɛndʒɪn ˈɛks` are spoken identically); put IPA in the value, keys stay ordinary spelling; phonetics are unaffected by `text_normalization` and work in any supported language. IPA is interpreted per symbol, so a typo yields a confidently wrong pronunciation rather than an error; listen to each new entry once.
- Best practices: use natural punctuation; add emotional context with `!` / `?`; break long content into paragraphs; keep unary requests under 60,000 characters (use the bidirectional WebSocket or split and concatenate for longer). Proxy requests server-side, never expose the API key client-side, and cache generated audio for repeated text.
- Browser playback: proxy through your backend and play via `<audio>` or Web Audio; never call the TTS API directly from the browser. Gotchas: Safari returns `Infinity` for `audio.duration` on blob URLs (use `AudioContext.decodeAudioData()`); an `AudioContext` must be created or resumed in a user-gesture click handler on Safari; raw codecs (`pcm`, `mulaw`, `alaw`) are not playable in the browser (use `mp3` or `wav`; estimate duration from byte count); revoke blob URLs (`URL.revokeObjectURL`) to avoid leaks, delaying revocation for downloads.
- Streaming TTS over WebSocket is documented in the streaming TTS page.
- xAI Grok TTS API (`api.x.ai/v1/tts`); distinct from OpenAI `audio/speech` (openai-realtime-audio) and Gemini TTS (google-gemini-api).
- Adapted from the official docs: `-f` is added to the `curl` commands that write the response to a file with `--output`, so an HTTP error (for example `401` or `429`) makes `curl` fail instead of saving the JSON error body under an audio or document file name.
- Source: https://docs.grok.com/developers/model-capabilities/audio/text-to-speech (retrieved 2026-12-07)

## Related

- [Text to speech: streaming WebSocket](./text-to-speech-streaming.md)
- [Custom voices](./custom-voices.md)
- [Voice overview](./voice-overview.md)
- [Speech to speech](./speech-to-speech.md)
