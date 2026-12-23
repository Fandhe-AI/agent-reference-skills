---
source: https://ai.google.dev/gemini-api/docs/generate-content/image-understanding, https://ai.google.dev/gemini-api/docs/generate-content/audio, https://ai.google.dev/gemini-api/docs/generate-content/video-understanding, https://ai.google.dev/gemini-api/docs/generate-content/document-processing, https://ai.google.dev/gemini-api/docs/generate-content/transcribe, https://ai.google.dev/gemini-api/docs/generate-content/media-resolution
---

# Multimodal understanding (generateContent)

Gemini analyzes images, audio, video, and documents and answers with text via `generateContent`. Aggregated sections, one per source (all under https://ai.google.dev/gemini-api/docs/generate-content/): `image-understanding` (primary), `audio`, `video-understanding`, `document-processing`, `transcribe`, `media-resolution`.

## Signature / Usage

### Image understanding

```python
from google import genai
from google.genai import types

with open('path/to/small-sample.jpg', 'rb') as f:
    image_bytes = f.read()

client = genai.Client()
response = client.models.generate_content(
  model='gemini-helium',
  contents=[
    types.Part.from_bytes(
      data=image_bytes,
      mime_type='image/jpeg',
    ),
    'Caption this image.'
  ]
)

print(response.text)
```

Object detection (bounding boxes scaled to [0, 1000]; descale to image size):

```python
prompt = "Detect all of the prominent items in the image. The box_2d should be [ymin, xmin, ymax, xmax] normalized to 0-1000."

image = Image.open("/path/to/image.png")

config = types.GenerateContentConfig(
  response_mime_type="application/json"
  )

response = client.models.generate_content(model="gemini-helium",
                                          contents=[image, prompt],
                                          config=config
                                          )

width, height = image.size
bounding_boxes = json.loads(response.text)

converted_bounding_boxes = []
for bounding_box in bounding_boxes:
    abs_y1 = int(bounding_box["box_2d"][0]/1000 * height)
    abs_x1 = int(bounding_box["box_2d"][1]/1000 * width)
    abs_y2 = int(bounding_box["box_2d"][2]/1000 * height)
    abs_x2 = int(bounding_box["box_2d"][3]/1000 * width)
    converted_bounding_boxes.append([abs_x1, abs_y1, abs_x2, abs_y2])
```

Notes:

- Two methods: inline image data (total request size less than 20MB including prompts) or the File API (larger files or reuse). Formats: `image/png`, `image/jpeg`, `image/webp`, `image/heic`, `image/heif`.
- Maximum 3,600 image files per request. Token calculation: 258 tokens if both dimensions are <= 384 pixels; larger images tiled into 768x768 tiles at 258 tokens each (crop unit roughly floor(min(width, height) / 1.5)).
- Tips: correct rotation, clear non-blurry images, place the text prompt after the image for a single image.

### Audio understanding

```python
myfile = client.files.upload(file="path/to/sample.mp3")

response = client.models.generate_content(
    model="gemini-helium", contents=["Describe this audio clip", myfile]
)

print(response.text)
```

Notes:

- Use cases: describe / summarize / answer questions about audio, transcription and translation, emotion detection, analysis of segments with timestamps. The Gemini API does not support real-time transcription here; use the Live API (and the Google Cloud Speech-to-Text API for dedicated real-time STT).
- Formats: `audio/wav`, `audio/mp3`, `audio/aiff`, `audio/aac`, `audio/ogg`, `audio/flac`, `audio/mpeg`, `audio/m4a`, `audio/l16`, `audio/opus`, `audio/alaw`, `audio/mulaw`, `audio/webm`.
- Technical: 32 tokens per second of audio (1,920 per minute); maximum 9.5 hours total per prompt; downsampled to 16 Kbps; multiple channels are combined into one.
- `audio_metadata` (`types.AudioMetadata` with `start_offset` / `end_offset` second strings) on a `Part` limits processing and billing to a clip.

### Video understanding

Adapted (not in the official docs): waits until the uploaded video is `ACTIVE`.

```python
import time

myfile = client.files.upload(file="path/to/sample.mp4")

while myfile.state.name == "PROCESSING":
    time.sleep(2)
    myfile = client.files.get(name=myfile.name)

if myfile.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {myfile.state.name}")

response = client.models.generate_content(
    model="gemini-helium", contents=[myfile, "Summarize this video. Then create a quiz with an answer key based on the information in this video."]
)
```

Clipping with `video_metadata` (set `media_processing` to `STATIC` whenever you pass it):

```python
response = client.models.generate_content(
    model='models/gemini-helium',
    contents=types.Content(
        parts=[
            types.Part(
                file_data=types.FileData(file_uri='https://www.youtube.com/watch?v=XEzRZ35urlk'),
                media_processing='STATIC',
                video_metadata=types.VideoMetadata(
                    start_offset='1250s',
                    end_offset='1570s'
                )
            ),
            types.Part(text='Please summarize the video in 3 sentences.')
        ]
    )
)
```

Automatic video processing mode (Python):

Adapted (not in the official docs): raises when the file does not become `ACTIVE`.

```python
import time
from google import genai
from google.genai import types

client = genai.Client()

video_file = client.files.upload(file="path/to/lecture.mp4")

while video_file.state.name == "PROCESSING":
    time.sleep(2)
    video_file = client.files.get(name=video_file.name)

if video_file.state.name != "ACTIVE":
    raise RuntimeError(f"File processing failed: {video_file.state.name}")

response = client.models.generate_content(
    model="gemini-helium",
    contents=[
        types.Part(
            file_data=types.FileData(
                file_uri=video_file.uri,
                mime_type=video_file.mime_type,
            ),
            media_processing="AUTO",  # "AUTO", "AGENTIC", or "STATIC"
        ),
        "What are the three main arguments presented?"
    ]
)
print(response.text)
```

Notes:

- Formats: `video/mp4`, `video/mpeg`, `video/quicktime`, `video/avi`, `video/x-flv`, `video/mpg`, `video/webm`, `video/wmv`, `video/3gpp`.
- Processing modes: `media_processing` is set per video `Part` (no request-level toggle). `"AUTO"` routes short videos through static processing and long videos through agentic processing. `"STATIC"` extracts frames at 1 FPS (audio at 1Kbps single channel, timestamps every second). `"AGENTIC"` navigates the timeline on demand and uses up to 88% fewer tokens for long-form content. `gemini-helium` defaults to `AUTO`; earlier models default to `STATIC`. `AUTO` and `AGENTIC` are supported on Gemini Carbon, Neon, Helium, Hydrogen, 3.8 Flash, 3.6 Flash, and 3.5 Flash Lite; `STATIC` on all Gemini models.
- When `media_processing` is omitted, the `AUTO` default applies only to these SDK minimum versions: Python `1.68.0`, JS / TS `1.46.0`, Go `1.51.0`, Java `1.44.0`, .NET `1.5.0`, Kotlin `0.5.0`. Older versions, unlisted languages, third-party SDKs, and direct REST callers fall back to `STATIC`; explicit `media_processing="AUTO"` always uses automatic routing. The Interactions API guide lists different minimums (see [video-understanding](../multimodal-input/video-understanding.md)). The typed `MediaProcessing.AUTO` enum value was added later, in Python / JS 3.10.0 and Go v1.83.0 per the SDK release notes.
- `video_metadata` with explicit `AUTO` returns `400 INVALID_ARGUMENT`.
- Agentic responses include `tool_call` and `tool_response` parts with the `MEDIA_PROCESSING` tool type. Pass the full response back as conversation history; no manual reply is needed.
- Static tokenization: 66 tokens per frame at low `media_resolution`, otherwise 258; audio 32 tokens per second; roughly 100 tokens per second at default (low), 300 at high.
- Models with 1M context process videos up to 3 hours by default (low media resolution), or 1 hour at high. Use `MM:SS` for timestamps; place the text prompt after the video; use streaming (`generate_content_stream`) for long requests to avoid 401 / timeout errors.
- Video generation is covered by Gemini Omni Flash, not this page.

### Document processing

```python
doc_data = httpx.get(doc_url).content

prompt = "Summarize this document"
response = client.models.generate_content(
    model="gemini-helium",
    contents=[
        types.Part.from_bytes(
            data=doc_data,
            mime_type='application/pdf',
        ),
        prompt
    ]
)

print(response.text)
```

Notes:

- PDFs, Microsoft Office, and OpenDocument files are supported: up to 50 MB per file, 1,000 pages per PDF, or 2,000 pages or slides per Office or OpenDocument file (inline and Files API). Spreadsheets: up to 50,000 cells per sheet.
- `document_metadata` (`start_page`, `end_page`, `content_layers` of `PAGE_IMAGE` / `PAGE_TEXT`) slices PDFs, documents, and presentations; `spreadsheet_metadata` (`sheet_index`, `visible_cells`, `content_layers` of `DATA` / `FORMULAS` / `VISUAL`) slices spreadsheets. Supported on Gemini 3 and Gemini 4 models; only the selected slice is counted and billed.
- Page image tokens: Gemini 4 and Gemini 3 use about 280 (`MEDIA_RESOLUTION_LOW`), 560 (`MEDIA_RESOLUTION_MEDIUM`, default), or 1,120 (`MEDIA_RESOLUTION_HIGH`) per page, counted under the `IMAGE` modality in `usage_metadata`. Gemini 2.5 uses a flat 258 per page.
- Embedded PDF text when `document_metadata` is omitted: Gemini 3 and 2.5 extract it at no extra token charge; `gemini-4-carbon`, `gemini-4-neon`, and `gemini-4-hydrogen` send and bill both page images and text; `gemini-helium` sends page images only. Explicitly requesting `PAGE_TEXT` bills the extracted text tokens.
- TXT, Markdown, HTML, and XML are extracted as plain text (layout, formatting, and charts lost). Rotate pages, avoid blur, and place the text prompt after a single page. Wait for an uploaded file to become `ACTIVE` before referencing it.

### Transcription (`gemini-transcribe-1`)

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.models.generate_content(
    model="gemini-transcribe-1",
    contents=[audio_file],
)

print(response.text)
```

```python
from google import genai
from google.genai import types

client = genai.Client(http_options={"api_version": "v1beta"})

audio_file = client.files.upload(file="path/to/sample.mp3")

response = client.models.generate_content(
    model="gemini-transcribe-1",
    contents=[audio_file],
    config=types.GenerateContentConfig(
        audio_transcription_config=types.AudioTranscriptionConfig(
            mode="SMART",
        )
    ),
)
transcript = " ".join(
    part.audio_transcription.text
    for part in response.parts or []
    if part.audio_transcription and part.audio_transcription.text
)
print(transcript)
```

Notes:

- Up to 93 languages with automatic detection; recordings up to 8 hours (15 minutes with diarization).
- `response.text` concatenates turns without spaces. For diarized, code-switched, or `SMART` output, iterate over all parts and join `part.audio_transcription.text` with spaces; default to `""` when a voice edit clears all text.
- `audio/l16` expects `s16le` samples; raw headerless `audio/alaw` and `audio/mulaw` are not supported by this model.
- Real-time streaming speech recognition uses the Live API with `gemini-transcribe-live-1` (see the live-realtime category).

### Media resolution

```python
config = types.GenerateContentConfig(
    media_resolution=types.MediaResolution.MEDIA_RESOLUTION_HIGH
)

response = client.models.generate_content(
    model='gemini-helium',
    contents=["Describe this image:", image_part],
    config=config
)
```

Per-part (Gemini 4 and Gemini 3, experimental, `v1beta`):

```python
client = genai.Client(
  http_options={
      'api_version': 'v1beta',
  }
)

image_part_high = types.Part.from_bytes(
    data=image_bytes_1,
    mime_type='image/jpeg',
    media_resolution=types.MediaResolution.MEDIA_RESOLUTION_HIGH
)
```

```json
"generation_config": {
  "media_resolution": "MEDIA_RESOLUTION_HIGH"
}
```

Notes:

- `MEDIA_RESOLUTION_ULTRA_HIGH` is per-part only (for example computer use). Token counts differ between Gemini 4 / Gemini 3 and earlier models (see the source for the Gemini 2.5 table). Per-part settings override global ones. Audio is tokenized at a fixed rate per second. `media_resolution` and `media_processing` (video) are independent.

## Options / Props

Video `Part` settings:

| Name | Values | Description |
| --- | --- | --- |
| `media_processing` | `"AUTO"`, `"AGENTIC"`, `"STATIC"` | Video processing mode. Defaults to `AUTO` on `gemini-helium` and `STATIC` on earlier models |
| `video_metadata.start_offset` / `end_offset` | Second strings such as `"1250s"` | Clip range |
| `video_metadata.fps` | `(0, 24]` | Frame sampling rate |
| `video_metadata.content_layers` | `FRAMES`, `AUDIO`, `TRANSCRIPT` | Layers to load; default `["FRAMES", "AUDIO"]` |

Video input methods:

| Input method | Max size | Recommended use case |
| --- | --- | --- |
| File API | 2GB per file (20GB per project) | Large files (100MB+), long videos (10min+), reusable files |
| Cloud Storage Registration | 2GB (per file, no storage limits) | Large files (100MB+), long videos (10min+), persistent, reusable files |
| Inline Data | < 100MB | Small files (<100MB), short duration (<1min), one-off inputs |
| YouTube URLs | N/A | Public YouTube videos |

`audio_transcription_config` fields (transcription):

| Field | Type | Description |
| --- | --- | --- |
| `language_codes` | Array of strings | BCP-47 codes (e.g. `["en-US"]`); omitted or `[]` auto-detects and handles code-switching |
| `custom_vocabulary` | Array of strings | Up to 1,000 custom terms, acronyms, or proper names |
| `word_timestamp` | Boolean | Include word start and end offsets for audio up to 8 hours |
| `diarization` | Boolean | Label up to 8 distinct speakers (`spk:0`, `spk:1`) on audio up to 15 minutes |
| `mode` | String | `"VERBATIM"` (default) or `"SMART"`. SMART enables Smart transcription and voice editing, and is incompatible with timestamps and diarization |
| `source_text` | String | (`SMART` only) Optional existing text (up to 64 KiB) to edit, rewrite, or format using spoken voice instructions |

`media_resolution` token counts, Gemini 4 and Gemini 3:

| MediaResolution | Image | Video | Audio | PDF |
| --- | --- | --- | --- | --- |
| `MEDIA_RESOLUTION_UNSPECIFIED` (Default) | 1120 | 70 | 25 (per second) | 560 |
| `MEDIA_RESOLUTION_LOW` | 280 | 70 | 25 (per second) | 280 + Native Text |
| `MEDIA_RESOLUTION_MEDIUM` | 560 | 70 | 25 (per second) | 560 + Native Text |
| `MEDIA_RESOLUTION_HIGH` | 1120 | 280 | 25 (per second) | 1120 + Native Text |
| `MEDIA_RESOLUTION_ULTRA_HIGH` | 2240 | N/A | N/A | N/A |

## Notes

- Adapted: the video upload examples wait for the file to become `ACTIVE` and raise otherwise; the official examples do not check for a failed file.
- Sources: <https://ai.google.dev/gemini-api/docs/generate-content/image-understanding> (Image understanding), <https://ai.google.dev/gemini-api/docs/generate-content/audio> (Audio understanding), <https://ai.google.dev/gemini-api/docs/generate-content/video-understanding> (Video understanding), <https://ai.google.dev/gemini-api/docs/generate-content/document-processing> (Document processing), <https://ai.google.dev/gemini-api/docs/generate-content/transcribe> (Transcription), <https://ai.google.dev/gemini-api/docs/generate-content/media-resolution> (Media resolution).
- API surface: generateContent tree. The Interactions API tree (multimodal-input category) has its own versions of these guides.
- Supported file input mechanisms are described in the files page of this category.
- Fetched 2026-12-23 with `?generate-content=true`: https://aistudio.google.com/docs/image-understanding, https://aistudio.google.com/docs/audio, https://aistudio.google.com/docs/video-understanding, https://aistudio.google.com/docs/document-processing, https://aistudio.google.com/docs/transcribe, https://aistudio.google.com/docs/media-resolution. The image segmentation section of the image guide is not reproduced here.
- Source: https://github.com/googleapis/python-genai/releases, https://github.com/googleapis/js-genai/releases and https://github.com/googleapis/go-genai/releases (fetched 2026-12-23) for the `MediaProcessing.AUTO` versions.

## Related

- [Files API and file input methods (generateContent)](./files.md)
- [Understand and count tokens (generateContent)](./tokens.md)
- [Image understanding (Interactions API tree)](../multimodal-input/image-understanding.md)
- [Media resolution (Interactions API tree)](../multimodal-input/media-resolution.md)
