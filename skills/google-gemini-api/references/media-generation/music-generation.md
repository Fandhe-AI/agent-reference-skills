---
source: https://ai.google.dev/gemini-api/docs/music-generation
---

# Music generation and editing with Lyria

Lyria 4 (`lyria-4`) generates 48 kHz stereo songs up to 5 minutes long, conditions new tracks on instrumental audio references, arranges uploaded instrumentals, and edits tracks across turns. `lyria-3.5` (including image-to-music) and `lyria-3-clip-preview` (30-second clips) remain available. All three work with the Interactions API and `generateContent`.

## Signature / Usage

Full-length song (`lyria-4`; pin `v1beta` and set a long client timeout):

```python
import base64
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
)

interaction = client.interactions.create(
    model="lyria-4",
    input="An epic cinematic orchestral piece about a journey home. Starts with a solo piano intro, builds through sweeping strings, and climaxes with a massive wall of sound.",
)

generated_audio = interaction.output_audio
if generated_audio and generated_audio.data:
    with open("song.mp3", "wb") as f:
        f.write(base64.b64decode(generated_audio.data))

lyrics = interaction.output_text
if lyrics:
    print(f"Lyrics:\n{lyrics}")
```

30-second clip (JavaScript):

```javascript
import { GoogleGenAI } from '@google/genai';
import * as fs from 'fs';

const client = new GoogleGenAI({ httpOptions: { apiVersion: 'v1beta' } });

const interaction = await client.interactions.create({
    model: 'lyria-3-clip-preview',
    input: 'A short instrumental acoustic guitar piece.',
});

const generatedAudio = interaction.output_audio;
if (generatedAudio) {
  if (generatedAudio?.data) {
    fs.writeFileSync('music.mp3', Buffer.from(generatedAudio.data, 'base64'));
  }
}

const lyrics = interaction.output_text;
if (lyrics) {
  console.log(`Lyrics:\n${lyrics}`);
}
```

30-second clip (REST):

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
-H "Content-Type: application/json" \
-H "Api-Revision: 2026-05-20" \
-H "x-goog-api-key: $GEMINI_API_KEY" \
-d '{
    "model": "lyria-3-clip-preview",
    "input": "A short instrumental acoustic guitar piece."
}'
```

WAV output (`lyria-4` defaults to MP3):

```python
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
)

interaction = client.interactions.create(
    model="lyria-4",
    input="A 60-second solo acoustic piano nocturne in D minor.",
    response_format={"type": "audio", "mime_type": "audio/wav"},
)
```

Instrumental audio reference (style conditioning):

```python
import base64
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
)

audio_ref = client.files.upload(file="reference_instrumental.wav")

interaction = client.interactions.create(
    model="lyria-4",
    input=[
        {
            "type": "text",
            "text": (
                "Using the tempo, warm harmonic progression, and groove of this "
                "instrumental reference, compose a new 90-second lo-fi jazz-hop "
                "track with brushed drums, upright bass, and Rhodes piano. "
                "Instrumental only."
            ),
        },
        {
            "type": "audio",
            "uri": audio_ref.uri,
            "mime_type": audio_ref.mime_type,
        },
    ],
)

if interaction.output_audio and interaction.output_audio.data:
    with open("style_guided.mp3", "wb") as f:
        f.write(base64.b64decode(interaction.output_audio.data))
```

Multi-turn editing with `previous_interaction_id` (generate, inpaint, extend):

```python
import base64
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
)

# Turn 1: Generate an initial 90-second song
turn1 = client.interactions.create(
    model="lyria-4",
    input=(
        "Create a 90-second nostalgic synthwave pop track at 112 BPM in A minor "
        "with analog arpeggios, punchy 80s drums, and female vocals about neon "
        "streets after rain."
    ),
)
print(turn1.output_text)  # Inspect section headers and lyrics for targeted edits

# Turn 2: Localized inpainting on a specific time window
turn2 = client.interactions.create(
    model="lyria-4",
    previous_interaction_id=turn1.id,
    input=(
        "Between 0:40 and 0:55, replace the synth lead with a soaring electric "
        "guitar solo while keeping everything before 0:40 and after 0:55 identical."
    ),
)

# Turn 3: Outpaint (extend the ending) from Turn 2
turn3 = client.interactions.create(
    model="lyria-4",
    previous_interaction_id=turn2.id,
    input=(
        "Extend the end of this song by 35 seconds with a stripped-back synth "
        "pad bridge that builds into one final anthemic chorus and a clean fade-out."
    ),
)

if turn3.output_audio and turn3.output_audio.data:
    with open("final_song.mp3", "wb") as f:
        f.write(base64.b64decode(turn3.output_audio.data))
```

Music from images (up to 10 images; `lyria-3.5` and `lyria-3-clip-preview` only):

```python
import base64

with open("desert_sunset.jpg", "rb") as f:
    image_bytes = f.read()
    image_b64 = base64.b64encode(image_bytes).decode("utf-8")

response = client.interactions.create(
    model="lyria-3.5",
    input=[
        {
            "type": "text",
            "text": "An atmospheric ambient track inspired by the mood and colors in this image.",
        },
        {
            "type": "image",
            "mime_type": "image/jpeg",
            "data": image_b64,
        },
    ],
)
```

Timestamps to control structure:

```python
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
)

prompt = """
[0:00 - 0:10] Intro: Begin with a soft lo-fi beat and muffled
              vinyl crackle.
[0:10 - 0:30] Verse 1: Add a warm Fender Rhodes piano melody
              and gentle vocals singing about a rainy morning.
[0:30 - 0:50] Chorus: Full band with upbeat drums and soaring
              synth leads. The lyrics are hopeful and uplifting.
[0:50 - 1:00] Outro: Fade out with the piano melody alone.
"""

interaction = client.interactions.create(
    model="lyria-4",
    input=prompt,
)
```

Iterating over raw `steps` (interleaved lyrics and audio):

```python
lyrics = []
audio_data = None

for step in interaction.steps:
    if step.type == "model_output":
        for content_block in step.content:
            if content_block.type == "audio":
                audio_data = base64.b64decode(content_block.data)
            elif content_block.type == "text":
                lyrics.append(content_block.text)

if lyrics:
    print("Lyrics:\n" + "\n".join(lyrics))

if audio_data:
    with open("output.mp3", "wb") as f:
        f.write(audio_data)
```

REST audio extraction:

```bash
curl ... | jq -r '.steps[] | select(.type=="model_output") | .content[] | select(.type=="audio") | .data' | base64 -d > output.mp3
```

## Options / Props

| Model | Model ID | Best for | Inputs | Duration | Output |
| --- | --- | --- | --- | --- | --- |
| Lyria 4 | `lyria-4` | Full songs, audio references, multi-turn and stem edits | Text, instrumental audio | ~45 s to 5 min | 48 kHz MP3 or WAV |
| Lyria 3.5 | `lyria-3.5` | Full songs from text or images | Text, image | Up to ~3 min | 44.1 kHz MP3 or WAV |
| Lyria 3 Clip | `lyria-3-clip-preview` | Short clips and loops from text or images | Text, image | 30 s | 44.1 kHz MP3 |

| Name | Type | Description |
|------|------|-------------|
| `model` | string | `lyria-4`, `lyria-3.5`, or `lyria-3-clip-preview` |
| `input` | string or list | Text prompt, or a list of content blocks: `text` plus one instrumental `audio` clip (`lyria-4`), or `text` plus up to 10 `image` blocks (`lyria-3.5`) |
| `previous_interaction_id` | string | `id` of a prior `lyria-4` interaction to edit; requires `store=True` (default) |
| `response_format` | object | `{"type": "audio", "mime_type": "audio/wav"}` requests 48 kHz stereo 16-bit PCM WAV; the `lyria-4` default is 192 kbps CBR MP3 |
| `interaction.output_audio` | property | Last generated audio block (base64 `data`, `mime_type`) |
| `interaction.output_text` | property | Lyrics and labeled song plan |

Audio reference modes (`lyria-4`), selected by prompt phrasing:

| Mode | Prompt phrasing | Timeline behavior |
| --- | --- | --- |
| Style conditioning | Ask for a new song inspired by the clip's groove, tempo, or palette | Unlocked new structure; samples up to a ~30-second style window |
| Direct arrangement | Ask to build around, remix, cover, swap instruments on, add vocals to, inpaint, or extend the clip | Locks to the uploaded timeline (up to ~5 minutes / 307 seconds) |

## Notes

- Lyria models are served on API version `v1beta`. The latest SDKs default to `v1`, so pin `v1beta` when creating the client to avoid `404` errors. The image, `steps`, and REST-extraction snippets reuse a client or response created as in the first example.
- Pricing: `lyria-4` is paid tier only, $0.10 per request regardless of length; every editing turn and every branch is a billed request. Requests blocked by safety filters that return no audio are not billed.
- Uploaded audio must be purely instrumental (no singing, speech, or humming): one WAV or MP3 clip per call, 3 seconds minimum, up to ~5 minutes (307 seconds). Otherwise the request fails with HTTP `400` and `error.code == "prohibited_content"`. To edit a vocal song generated by `lyria-4`, chain turns instead of re-uploading it.
- Edits: target a timestamp window (`M:SS` to `M:SS`), a named section from `interaction.output_text`, or lyrics; append, prepend (say "prepend", not "replace the intro"), or insert sections up to ~5 minutes total; isolate, remove, add, or swap one stem per call.
- Stored `lyria-4` interactions follow the 55-day paid tier retention. If an earlier turn used a Files API audio reference, chaining fails after that file expires (48 hours); pass inline audio `data` to keep the chain editable.
- `lyria-3-clip-preview` always generates a 30-second clip. `lyria-3.5` and `lyria-3-clip-preview` are single-turn only.
- Convenience properties return only the last audio or text block; iterate `steps` to read every block.
- Not supported on `lyria-4`: image input, `system_instruction`, and unsupported audio MIME types such as `audio/l16` (`400 INVALID_ARGUMENT`); thinking configuration, Google Search grounding, tools, Batch API, Flex and Priority inference, context caching, and the Live API. `stream=True` buffers until generation completes.
- Migrating from `lyria-3.5`: change the model ID, keep `v1beta` pinned, raise the client timeout (for example, to 300 seconds), keep image prompts on `lyria-3.5`, and remove unsupported parameters. `lyria-4` songs are at least ~45 seconds.
- Custom lyrics: write your own lyrics with section tags such as `[Verse]`, `[Chorus]`, `[Bridge]`, separated from musical directions. Lyria 4 and Lyria 3.5 generate lyrics in the language of the prompt. Prompt "Instrumental only, no vocals." for instrumental tracks.
- Safety: describe a style, not an artist; prompts that imitate a specific artist or contain copyrighted lyrics may be blocked. All outputs carry a SynthID audio watermark; `lyria-4` outputs also embed C2PA metadata. Results vary between calls.
- Lyria RealTime (`lyria-realtime-exp`) and the Live Music API were shut down on December 15, 2026, with no automatic rerouting.
- Distinct from OpenAI offerings: openai-images-video and openai-realtime-audio do not cover music generation; this page is Gemini-specific.
- Page also has Java, Go, C# and CLI examples; not reproduced here.
- Source: https://aistudio.google.com/docs/music-generation (fetched 2026-12-23).

## Related

- [lyria-prompt-guide.md](./lyria-prompt-guide.md)
- [speech-generation.md](./speech-generation.md)
