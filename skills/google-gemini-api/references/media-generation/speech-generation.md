---
source: https://ai.google.dev/gemini-api/docs/speech-generation
---

# Text-to-speech generation (TTS)

Transform text into single-speaker or multi-speaker audio with Gemini TTS (`gemini-3.8-flash-tts`, `gemini-3.8-flash-lite-tts`). Delivery is controlled with structured turn metadata (`speech_metadata`) and inline vocal tags.

## Signature / Usage

Requires `google-genai >= 2.25.0` (Python) or `@google/genai >= 2.24.0` (JavaScript), or REST. Gemini TTS is served on `v1beta` only, and SDK 3.0.0 and later default to `v1`, so pin `v1beta` when creating the client.

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Have a wonderful day!",
            "annotations": [{
                "type": "speech_metadata",
                "style": "cheerful and friendly",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": "Kore"},
        ]
    },
)

with open("out.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

```javascript
import {GoogleGenAI} from '@google/genai';
import * as fs from 'node:fs';

async function main() {
   const client = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

   const interaction = await client.interactions.create({
      model: 'gemini-3.8-flash-tts',
      input: [{
         type: 'user_input',
         content: [{
            type: 'text',
            text: 'Have a wonderful day!',
            annotations: [{
               type: 'speech_metadata',
               style: 'cheerful and friendly',
            }],
         }],
      }],
      response_format: { type: 'audio' },
      generation_config: {
         speech_config: [
            { voice: 'Kore' },
         ],
      },
   });

   if (interaction.output_audio?.data) {
      const audioBuffer = Buffer.from(interaction.output_audio.data, 'base64');
      fs.writeFileSync('out.wav', audioBuffer);
   }
}
await main();
```

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-3.8-flash-tts",
    "input": [{
      "type": "user_input",
      "content": [{
        "type": "text",
        "text": "Have a wonderful day!",
        "annotations": [{
          "type": "speech_metadata",
          "style": "cheerful and friendly"
        }]
      }]
    }],
    "response_format": {
       "type": "audio"
     },
    "generation_config": {
      "speech_config": [
        { "voice": "Kore" }
      ]
    }
  }' | jq -r '[.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio")] | last | .data' | base64 --decode > out.wav
```

Multi-speaker (`speech_config` is an object with `speakers`; every turn names its `speaker`):

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "How's it going today Jane?",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Joe",
                    "style": "cheerful and friendly",
                }],
            },
            {
                "type": "text",
                "text": "Not too bad, how about you? Ready to test these new voices?",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Jane",
                    "style": "calm and relaxed",
                }],
            },
        ],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": {
            "speakers": [
                {"speaker": "Joe", "voice": "Puck"},
                {"speaker": "Jane", "voice": "Kore"},
            ],
        }
    },
)

with open("out.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

Style metadata plus inline tags:

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [
            {
                "type": "text",
                "text": "Wait... <short pause> look under that fallen log! Is that a blue-spotted salamander?",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Dr. Anya",
                    "style": "whispered urgently",
                }],
            },
            {
                "type": "text",
                "text": "<gasp> No way! <laugh> We've been searching for this species all season!",
                "annotations": [{
                    "type": "speech_metadata",
                    "speaker": "Liam",
                    "style": "warm and enthusiastic",
                }],
            },
        ],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": {
            "speakers": [
                {"speaker": "Dr. Anya", "voice": "Kore"},
                {"speaker": "Liam", "voice": "Puck"},
            ],
        }
    },
)

with open("out.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

Streaming:

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

stream = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Have a wonderful day!",
            "annotations": [{
                "type": "speech_metadata",
                "style": "cheerful and friendly",
            }],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={
        "speech_config": [
            {"voice": "Kore"},
        ]
    },
    stream=True,
)

for event in stream:
    if event.event_type == "step.delta":
        if event.delta.type == "audio":
            audio_data = base64.b64decode(event.delta.data)
```

Audio format selection:

```python
import base64
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-3.8-flash-tts",
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Have a wonderful day!",
            "annotations": [{
                "type": "speech_metadata",
                "style": "cheerful and friendly",
            }],
        }],
    }],
    response_format={
        "type": "audio",
        "mime_type": "audio/l16",
        "sample_rate": 24000,
    },
    generation_config={
        "speech_config": [
            {"voice": "Kore"},
        ]
    },
)

with open("out.pcm", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))
```

Extended Voice Library listing:

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

# Filter the Voice Library by language, gender, pitch, domain context, and keyword
response = client.voices.list(
    language_code=["en-US", "en-GB"],
    gender=["female"],
    pitch=["medium", "low"],
    contexts=["Audiobook", "Conversational"],
    type_=["prebuilt"],
    search="warm",
    page_size=50,
)

for voice in response.voices or []:
    print(
        f"{voice.id} | {voice.display_name} ({voice.language_code},"
        f" {voice.accent}, {voice.gender}, pitch={voice.pitch}):"
        f" {voice.description}"
    )
```

## Options / Props

Audio output formats (`response_format.mime_type`):

| `mime_type` value | Format | Description |
| :--- | :--- | :--- |
| `"audio/wav"` *(unary default)* | WAV | Complete WAV file with a RIFF header (24 kHz, mono, 16-bit PCM). |
| `"audio/l16"` *(streaming default)* | Linear PCM | Headerless raw 16-bit signed little-endian linear PCM (24 kHz, mono). |
| `"audio/mulaw"` | μ-law | G.711 μ-law companded audio (North American and Japanese telephony, 8 kHz). |
| `"audio/alaw"` | A-law | G.711 A-law companded audio (European and international telephony, 8 kHz). |

`sample_rate` in Hertz can also be set (for example `24000`, `16000`, `8000`; defaults to `24000`).

Voices list filters (`client.voices.list()` / `GET /v1beta/voices`):

| Parameter | Type | Description |
|---|---|---|
| `language_code` | `list[str]` | BCP-47 language tag(s). Case-insensitive exact match |
| `region_code` | `list[str]` | ISO 3166-1 alpha-2 or UN M.49 region code(s) |
| `accent` | `list[str]` | Regional accent descriptor(s) |
| `gender` | `list[str]` | `"female"`, `"male"`, or `"neutral"` |
| `pitch` | `list[str]` | `"low"`, `"medium"`, or `"high"` |
| `persona` | `list[str]` | Vocal persona or character archetype |
| `contexts` (`context` in REST) | `list[str]` | Optimal usage domain (for example `"Audiobook"`) |
| `type` (`type_` in Python) | `list[str]` | `"prebuilt"`, `"prompted"`, or `"replicated"` |
| `search` | `str` | Free-text substring search on `display_name` and `description` |
| `page_size` | `int` | Voices per page (default 50, max 1000) |
| `page_token` | `str` | `response.next_page_token` for the next page |

Supported models:

| Model | Single speaker | Multi-speaker | Voice design | Voice replication | Voice remixing |
|---|---|---|---|---|---|
| `gemini-3.8-flash-tts` | yes | yes | yes | yes | yes |
| `gemini-3.8-flash-lite-tts` | yes | yes | yes | yes | yes |
| `gemini-3.1-flash-tts-preview` | yes | yes | no | no | no |
| `gemini-2.5-pro-preview-tts` | yes | yes | no | no | no |

Prebuilt studio voices (30): Zephyr (Bright), Puck (Upbeat), Charon (Informative), Kore (Firm), Fenrir (Excitable), Leda (Youthful), Orus (Firm), Aoede (Breezy), Callirrhoe (Easy-going), Autonoe (Bright), Enceladus (Breathy), Iapetus (Clear), Umbriel (Easy-going), Algieba (Smooth), Despina (Smooth), Erinome (Clear), Algenib (Gravelly), Rasalgethi (Informative), Laomedeia (Upbeat), Achernar (Soft), Alnilam (Firm), Schedar (Even), Gacrux (Mature), Pulcherrima (Forward), Achird (Friendly), Zubenelgenubi (Casual), Vindemiatrix (Gentle), Sadachbia (Lively), Sadaltager (Knowledgeable), Sulafat (Warm).

Custom voice limits:

| Voice type | Storage mode | Quota / limit | Retention (TTL) |
|---|---|---|---|
| Stateful voices (`voice_...`) | `store=True` | 200 voices per project (shared across prompted and replicated) | 1 year from last use (resets on each use) |
| Stateless voice keys (`voicekey_...`) | `store=False` | Client-managed | 7 days |

## Notes

- Without the `v1beta` pin, TTS models return `404` `not_found`, and `v1beta`-only fields such as `speech_config` return `400` `invalid_request`.
- `gemini-3.1-flash-tts-preview`, `gemini-2.5-flash-preview-tts` and `gemini-2.5-pro-preview-tts` shut down on January 30, 2027 (replacements: `gemini-3.8-flash-tts` / `gemini-3.8-flash-lite-tts`).
- Use `gemini-3.8-flash-tts` for maximum fidelity, nuanced acting, complex multi-speaker dialogue, and long-form narration; use `gemini-3.8-flash-lite-tts` for high-volume production, voice agent cascades, and everyday single-speaker speech. Both share the same API schema.
- TTS models accept text-only inputs and produce audio-only outputs. TTS differs from Live API speech, which is for interactive, unstructured audio; TTS is for exact text recitation (podcast, audiobook).
- `text` is treated strictly as a verbatim transcript. Put sustained turn-level delivery (emotion, pacing, prosody) in `speech_metadata.style`; put point-in-time vocal events inline with angle brackets (for example `<short pause>`, `<sigh>`, `<laugh>`, `<cough>`, `<breath>`, `<long pause>`). Use English inline tags even for non-English transcripts. Capitalize words for emphasis. Wrap listener reactions in pipes (`|oh hmm|`) for backchannels in multi-speaker turns.
- `speech_config` is an array (`[{"voice": "..."}]`) for single speaker and an object (`{"speakers": [...]}`) for multi-speaker.
- Streaming (`stream: true`) returns headerless raw L16 PCM chunks by default; unary returns WAV.
- Single-request multi-speaker supports up to 2 speakers using prebuilt voices; to combine designed or replicated voices, synthesize each turn individually and request `audio/l16` or strip the 44-byte WAV header before concatenating.
- Languages are auto-detected: `gemini-3.8-flash-tts` supports over 130 languages and `gemini-3.8-flash-lite-tts` over 100 (see the official page for the per-language table).
- Migration from `gemini-3.1-flash-tts-preview` or earlier: move directions into `speech_metadata`, specify `speaker` on every multi-speaker turn, design personas upfront in Voice design, and account for default WAV (`audio/wav`) output on unary requests (earlier models returned raw `audio/l16`; set `response_format.mime_type` to keep PCM, mu-law, or A-law).
- Voice agents: one TTS call per turn; let the voice carry identity; keep `style` empty or one short constant string.
- Availability: Interactions API (`v1beta`). The same source also mentions `AUDIO_L16` for `generateContent`.
- Distinct from OpenAI Realtime API / TTS: see openai-realtime-audio. Gemini Live API speech is covered separately in live-realtime.
- Source: https://aistudio.google.com/docs/speech-generation (fetched 2026-12-23).
- Source: https://aistudio.google.com/docs/deprecations (fetched 2026-12-23; shutdown date).

## Related

- [voice-design.md](./voice-design.md)
- [voice-replication.md](./voice-replication.md)
- [music-generation.md](./music-generation.md)
