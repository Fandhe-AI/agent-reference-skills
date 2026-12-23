---
source: https://ai.google.dev/gemini-api/docs/generate-content/music-generation
---

# Music generation (generateContent)

Generate and edit music with Lyria via `generateContent` (or the Interactions API). Lyria 4 (`lyria-4`) generates 48 kHz stereo songs up to 5 minutes long, accepts instrumental audio references, and supports multi-turn editing by passing back the signed audio `Part`. `lyria-3.5` and `lyria-3-clip-preview` remain available.

## Signature / Usage

Full-length song (`lyria-4`; pin `v1beta` and set a long client timeout):

```python
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
)

response = client.models.generate_content(
    model="lyria-4",
    contents=(
        "An epic cinematic orchestral piece about a journey home. "
        "Starts with a solo piano intro, builds through sweeping "
        "strings, and climaxes with a massive wall of sound."
    ),
)

for part in response.parts:
    if part.text is not None:
        print(part.text)
    elif part.inline_data is not None:
        with open("song.mp3", "wb") as f:
            f.write(part.inline_data.data)
        print("Audio saved to song.mp3")
```

30-second clip (JavaScript):

```javascript
  import { GoogleGenAI } from "@google/genai";
  import * as fs from "node:fs";

  const ai = new GoogleGenAI({ httpOptions: { apiVersion: "v1beta" } });

  async function main() {
    const response = await ai.models.generateContent({
      model: "lyria-3-clip-preview",
      contents: "Create a 30-second cheerful acoustic folk song with " +
                "guitar and harmonica.",

    });

    for (const part of response.candidates[0].content.parts) {
      if (part.text) {
        console.log(part.text);
      } else if (part.inlineData) {
        const buffer = Buffer.from(part.inlineData.data, "base64");
        fs.writeFileSync("clip.mp3", buffer);
        console.log("Audio saved to clip.mp3");
      }
    }
  }

  await main();
```

30-second clip (REST):

```bash
  curl -s -X POST \
    "https://generativelanguage.googleapis.com/v1beta/models/lyria-3-clip-preview:generateContent" \
    -H "x-goog-api-key: $GEMINI_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{
      "contents": [{
        "parts": [
          {"text": "Create a 30-second cheerful acoustic folk song with guitar and harmonica."}
        ]
      }]
    }'
```

Multi-turn editing (pass back the audio `Part` with its `thought_signature`):

```python
from google import genai
from google.genai import types

client = genai.Client(
    http_options=types.HttpOptions(api_version="v1beta", timeout=300_000)
)

# Turn 1: Generate initial song
turn1 = client.models.generate_content(
    model="lyria-4",
    contents=(
        "Create a 90-second nostalgic synthwave pop track at 112 BPM in A minor "
        "with analog arpeggios, punchy 80s drums, and female vocals."
    ),
)

# Locate the generated audio Part (carries Part.thought_signature)
turn1_audio_part = next(p for p in turn1.parts if p.inline_data is not None)

# Turn 2: Localized inpainting on a time window using the signed Part
turn2 = client.models.generate_content(
    model="lyria-4",
    contents=[
        turn1_audio_part,
        (
            "Between 0:40 and 0:55, replace the synth lead with a soaring "
            "electric guitar solo while keeping everything before 0:40 and "
            "after 0:55 identical."
        ),
    ],
)

turn2_audio_part = next(p for p in turn2.parts if p.inline_data is not None)

# Turn 3: Outpaint (extend the ending) from Turn 2
turn3 = client.models.generate_content(
    model="lyria-4",
    contents=[
        turn2_audio_part,
        (
            "Extend the end of this song by 35 seconds with a stripped-back "
            "synth bridge, one final anthemic chorus, and a clean fade-out."
        ),
    ],
)

for part in turn3.parts:
    if part.inline_data is not None:
        with open("final_song.mp3", "wb") as f:
            f.write(part.inline_data.data)
```

Image input (`lyria-3.5`):

```python
  from PIL import Image

  image = Image.open("desert_sunset.jpg")

  response = client.models.generate_content(
      model="lyria-3.5",
      contents=[
          "An atmospheric ambient track inspired by the mood and "
          "colors in this image.",
          image,
      ],
  )
```

Timestamps to control structure:

```python
    prompt = """
    [0:00 - 0:10] Intro: Begin with a soft lo-fi beat and muffled
                  vinyl crackle.
    [0:10 - 0:30] Verse 1: Add a warm Fender Rhodes piano melody
                  and gentle vocals singing about a rainy morning.
    [0:30 - 0:50] Chorus: Full band with upbeat drums and soaring
                  synth leads. The lyrics are hopeful and uplifting.
    [0:50 - 1:00] Outro: Fade out with the piano melody alone.
    """

    response = client.models.generate_content(
        model="lyria-4",
        contents=prompt,
    )
```

Parse all parts (do not assume lyrics come first):

```python
  lyrics = []
  audio_data = None

  for part in response.parts:
      if part.text is not None:
          lyrics.append(part.text)
      elif part.inline_data is not None:
          audio_data = part.inline_data.data

  if lyrics:
      print("Lyrics:\n" + "\n".join(lyrics))

  if audio_data:
      with open("output.mp3", "wb") as f:
          f.write(audio_data)
```

## Options / Props

| Model | Model ID | Best for | Inputs | Duration | Output |
| --- | --- | --- | --- | --- | --- |
| Lyria 4 | `lyria-4` | Full songs, audio references, multi-turn and stem edits | Text, instrumental audio | ~45 s to 5 min | 48 kHz MP3 or WAV |
| Lyria 3.5 | `lyria-3.5` | Full songs from text or images | Text, image | Up to ~3 min | 44.1 kHz MP3 or WAV |
| Lyria 3 Clip | `lyria-3-clip-preview` | Short clips and loops from text or images | Text, image | 30 s | 44.1 kHz MP3 |

## Notes

- Lyria models are served on API version `v1beta`. The latest SDKs default to `v1`, so pin `v1beta` when creating the client to avoid `404` errors.
- Output defaults to MP3. For WAV, set `generationConfig.responseFormat.audio.mimeType` to `"AUDIO_WAV"`; on `generateContent` this override is supported through the REST API only. For typed SDK support, use the Interactions API.
- Editing (`lyria-4`): the generated audio `Part` carries an encrypted `thought_signature`, which can reach ~5 MB for 5-minute tracks. Forward the `Part` object directly with the edit instruction. Each turn is billed as a request ($0.10, paid tier only).
- Audio references (`lyria-4`): one purely instrumental WAV or MP3 clip per call, 3 seconds to ~5 minutes (307 seconds). Uploads with detected vocals are blocked with `prompt_feedback.block_reason` set to `PROHIBITED_CONTENT`.
- Image input (up to 10 images) works on `lyria-3.5` and `lyria-3-clip-preview`, not on `lyria-4`. `system_instruction` returns `400 INVALID_ARGUMENT` on `lyria-4`, and thinking configuration, tools, Batch, Flex, and Priority are not supported.
- `lyria-3.5` and `lyria-3-clip-preview` are single-turn only and do not return thought signatures. The Clip model always generates 30 seconds.
- Custom lyrics use section tags `[Verse]`, `[Chorus]`, `[Bridge]`; timestamps like `[0:00 - 0:10]` control structure. Prompt "Instrumental only, no vocals." for instrumental tracks. Prompt in the language you want the lyrics in.
- Safety filters may block prompts that name specific artists or contain copyrighted lyrics. Outputs carry a SynthID audio watermark; `lyria-4` outputs also embed C2PA metadata. Results vary between calls.
- Lyria RealTime was shut down on December 15, 2026 (archived in the live-realtime category, a separate Live API surface).
- Distinct from OpenAI audio and Sora media features (openai-images-video skill, openai-realtime-audio skill).
- Source: https://aistudio.google.com/docs/music-generation?generate-content=true (fetched 2026-12-23).

## Related

- [TTS, voice design, voice replication (generateContent)](./speech-generation.md)
- [Image generation (generateContent)](./image-generation.md)
