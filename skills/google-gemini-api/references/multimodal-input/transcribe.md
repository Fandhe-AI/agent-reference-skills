---
source: https://ai.google.dev/gemini-api/docs/transcribe
---

# Audio transcription

The Gemini API converts speech in audio files into text using Gemini Transcribe 1 (`gemini-transcribe-1`): recordings up to 8 hours across up to 93 languages, with word-level timestamps, speaker diarization (up to 8 speakers), custom vocabulary (up to 1,000 terms), and Smart transcription with voice editing.

## Signature / Usage

Python:

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
)

print(response.output_text)
```

JavaScript:

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

const audioFile = await ai.files.upload({
  file: "path/to/sample.mp3",
  config: { mimeType: "audio/mp3" },
});

const response = await ai.interactions.create({
  model: "gemini-transcribe-1",
  input: [
    {
      type: "audio",
      uri: audioFile.uri,
      mime_type: audioFile.mimeType,
    },
  ],
});

console.log(response.output_text);
```

REST:

```bash
# First upload the file via the Files API, then pass its URI:
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-transcribe-1",
    "input": [
      {
        "type": "audio",
        "uri": "YOUR_FILE_URI",
        "mime_type": "audio/mp3"
      }
    ]
  }'
```

Language hints (Python):

```python
generation_config = {
    "transcription_config": {
        "language_codes": ["es-ES"],
    }
}
```

Custom vocabulary (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "custom_vocabulary": ["Gemini", "Kubernetes", "BigQuery"],
        }
    },
)

print(response.output_text)
```

Speaker diarization (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": {
                "type": "verbatim",
                "diarization_mode": "speaker",
            }
        }
    },
)

print(response.output_text)
```

Word-level timestamps combined with diarization (Python config; recordings up to 15 minutes):

```python
generation_config = {
    "transcription_config": {
        "mode": {
            "type": "verbatim",
            "diarization_mode": "speaker",
            "timestamp_granularities": ["word"],
        },
    }
}
```

Smart transcription (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": "smart",
        }
    },
)
print(response.output_text)
```

Voice editing of existing text with `source_text` (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/edit_command.mp3")

response = client.interactions.create(
    model="gemini-transcribe-1",
    input=[
        {
            "type": "audio",
            "uri": audio_file.uri,
            "mime_type": audio_file.mime_type,
        }
    ],
    generation_config={
        "transcription_config": {
            "mode": {
                "type": "smart",
                "source_text": "The meeting is at 2:00 PM tomorrow in building 42.",
            }
        }
    },
)

print(response.output_text)
```

Parsing word annotations (Python):

```python
def extract_word_annotations(response):
    words = []
    for step in getattr(response, "steps", []) or []:
        for content in getattr(step, "content", []) or []:
            for annotation in getattr(content, "annotations", []) or []:
                if getattr(annotation, "type", None) == "word_info":
                    words.append(annotation)
    return words

words = extract_word_annotations(response)

for w in words:
    speaker = f"[{w.speaker}] " if getattr(w, "speaker", None) else ""
    start = getattr(w, "start_offset", "")
    end = getattr(w, "end_offset", "")
    timing = f"({start} -> {end}) " if start and end else ""
    print(f"{speaker}{timing}{w.text}")
```

Response shape with word annotations (REST):

```json
{
  "id": "interactions/abc123xyz",
  "status": "completed",
  "steps": [
    {
      "id": "step_001",
      "type": "model_output",
      "content": [
        {
          "type": "text",
          "text": "Hello world",
          "annotations": [
            {
              "type": "word_info",
              "text": "Hello",
              "speaker": "spk:0",
              "language_code": "en",
              "start_offset": "0.100s",
              "end_offset": "0.400s"
            },
            {
              "type": "word_info",
              "text": "world",
              "speaker": "spk:0",
              "language_code": "en",
              "start_offset": "0.500s",
              "end_offset": "0.800s"
            }
          ]
        }
      ]
    }
  ]
}
```

## Options / Props

Set fields within `transcription_config` in `generation_config`:

| Field | Type | Description |
|-------|------|-------------|
| `language_codes` | Array of strings | BCP-47 language codes (e.g., `["en-US"]`). If omitted or empty (`[]`), the model automatically detects the language and handles code-switching. |
| `custom_vocabulary` | Array of strings | Up to 1,000 custom terms, acronyms, or proper names to bias speech recognition. |
| `mode` | Object or String | Transcription mode configuration. Accepts `"smart"` (enables Smart transcription and voice editing by default), a smart mode object (`{"type": "smart", ...}`), or a verbatim mode object (`{"type": "verbatim", ...}`). Defaults to verbatim transcription. |
| `mode.type` | String | Mode identifier when `mode` is an object. Set to `"smart"` or `"verbatim"`. |
| `mode.source_text` | String | (Smart mode only) Optional pre-existing reference text (up to 64 KiB) to edit, rewrite, or format using spoken voice instructions. |
| `mode.timestamp_granularities` | Array of strings | (Verbatim mode only) Pass `["word"]` to enable word start and end offsets for audio up to 8 hours. |
| `mode.diarization_mode` | String | (Verbatim mode only) Pass `"speaker"` to identify and label up to 8 distinct speakers on audio up to 15 minutes. |

Transcription modes (verbatim vs smart):

| Spoken audio | `verbatim` output | `smart` output |
|---|---|---|
| "Um, so for the meeting, I think we should, uh, invite Alice and, wait no, Bob and Carol." | "Um so for the meeting I think we should uh invite Alice and wait no Bob and Carol." | "For the meeting, I think we should invite Bob and Carol." |
| "First item review budget second item finalize timeline third item send recap" | "first item review budget second item finalize timeline third item send recap" | "1. Review budget 2. Finalize timeline 3. Send recap" |

Supported languages: automatic detection and code-switching across up to 93 languages, including these BCP-47 locales: Afrikaans `af-ZA`; Amharic `am-ET`; Arabic (Egypt) `ar-EG`; Armenian `hy-AM`; Assamese `as-IN`; Azerbaijani `az-AZ`; Belarusian `be-BY`; Bengali (Bangladesh) `bn-BD`; Bengali (India) `bn-IN`; Bosnian `bs-BA`; Bulgarian `bg-BG`; Bulgarian (Aromanian) `rup-BG`; Burmese `my-MM`; Cantonese (Traditional) `yue-Hant-HK`; Catalan `ca-ES`; Cebuano `ceb`; Central Khmer `km-KH`; Croatian `hr-HR`; Czech `cs-CZ`; Danish `da-DK`; Dutch `nl-NL`; English (Great Britain) `en-GB`; English (India) `en-IN`; English (United States) `en-US`; Estonian `et-EE`; Farsi `fa-IR`; Filipino `fil-PH`; Finnish `fi-FI`; French `fr-FR`; Galician `gl-ES`; Georgian `ka-GE`; German `de-DE`; Greek `el-GR`; Gujarati `gu-IN`; Hausa `ha-NG`; Hebrew `he-IL`; Hindi `hi-IN`; Hungarian `hu-HU`; Icelandic `is-IS`; Indonesian `id-ID`; Italian `it-IT`; Vietnamese `vi-VN`; Japanese `ja-JP`; Javanese `jv-ID`; Kabuverdianu `kea-CV`; Kannada `kn-IN`; Kazakh `kk-KZ`; Korean `ko-KR`; Kyrgyz `ky-KG`; Latvian `lv-LV`; Lingala `ln-CD`; Lithuanian `lt-LT`; Macedonian `mk-MK`; Malay `ms-MY`; Malayalam `ml-IN`; Maltese `mt-MT`; Mandarin Chinese (Simplified) `cmn-Hans-CN`; Marathi `mr-IN`; Mongolian `mn-MN`; Nepali `ne-NP`; Norwegian `nb-NO`; Oriya `or-IN`; Polish `pl-PL`; Portuguese (Brazil) `pt-BR`; Portuguese (Portugal) `pt-PT`; Punjabi `pa-IN`; Punjabi (Gurmukhi script) `pa-Guru-IN`; Romanian `ro-RO`; Russian `ru-RU`; Serbian `sr-RS`; Sindhi (Arabic script) `sd-Arab-IN`; Slovak `sk-SK`; Slovenian `sl-SI`; Spanish (Latin America) `es-419`; Spanish (United States) `es-US`; Swahili (Kenya) `sw-KE`; Swedish `sv-SE`; Tajik `tg-TJ`; Telugu `te-IN`; Thai `th-TH`; Turkish `tr-TR`; Ukrainian `uk-UA`; Uzbek `uz-UZ`.

## Notes

- Verbatim mode is the default and is required for timestamps or diarization. Smart transcription (`"smart"`) cannot be combined with `timestamp_granularities` or `diarization_mode`.
- Voice editing is enabled by default in `smart` mode. Each unary `interactions.create` request is independent, so `source_text` is not persisted between calls: pass the `output_text` of each turn as the `source_text` of the next one.
- `word_info` annotations are returned in `verbatim` mode. With `timestamp_granularities: ["word"]` each entry is one word with `start_offset` and `end_offset`; without it each entry spans a full segment (`speaker` and/or `language_code`, no timestamp offsets).
- `start_index` and `end_index` on `word_info` are UTF-8 byte offsets into `content.text`, not character or UTF-16 indices.
- Diarization tags segments with labels such as `spk:0` / `spk:1`. For recordings longer than 15 minutes, disable diarization or split the audio.
- For multi-hour recordings (for example, 1-8 hours), set `background=True` and poll `client.interactions.get(interaction.id)` until `status == "completed"` to avoid synchronous HTTP timeouts.
- Supported audio MIME types: `audio/wav`, `audio/mp3`, `audio/aiff`, `audio/aac`, `audio/ogg`, `audio/flac`, `audio/mpeg`, `audio/m4a`, `audio/l16;rate=<Hz>` (explicit `;rate=<Hz>` required; `s16le` samples), `audio/opus`, `audio/webm`. G.711 (A-law / μ-law) is supported only inside a container such as WAV or AU; raw headerless `audio/alaw` and `audio/mulaw` are not supported.
- File input: upload with `client.files.upload`, or pass external HTTP or signed URLs (up to 15 MB), registered Google Cloud Storage URIs (up to 2 GB), or inline base64 audio.
- Best practices: provide clean audio; give language hints when known; keep custom vocabulary to distinct domain terms.
- Migrating from `gemini-3.5-transcribe`: replace the model string; the request schema is the same. On `gemini-transcribe-1`, `custom_vocabulary` works with diarization and word-level timestamps.
- Real-time streaming speech recognition uses the Live API with `gemini-transcribe-live-1` (see the live-realtime category, live-transcribe).
- Page also has Go examples; not reproduced here.
- API availability: Interactions API (`generation_config.transcription_config`). The examples set `api_version` to `v1beta`.
- Distinct from OpenAI speech-to-text / Realtime audio (openai-realtime-audio skill).
- Source: https://aistudio.google.com/docs/transcribe and https://aistudio.google.com/docs/models/gemini-transcribe-1 (fetched 2026-12-23).

## Related

- [audio-understanding](./audio-understanding.md)
- [files-api](./files-api.md)
