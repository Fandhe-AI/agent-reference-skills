---
source: https://ai.google.dev/gemini-api/docs/media-resolution
---

# Media resolution

The `media_resolution` parameter controls how the Gemini API processes images, videos, audio and PDF documents by setting the maximum number of tokens allocated for media inputs, trading response quality against latency and cost. Visual and document inputs scale token allocation with the setting; audio is tokenized at a fixed rate per second at all levels.

## Signature / Usage

Per-content-item resolution (Gemini 4 and Gemini 3 models), Python:

```python
from google import genai

client = genai.Client()

myfile = client.files.upload(file="path/to/image.jpg")

interaction = client.interactions.create(
    model="gemini-helium",
    input=[
        {"type": "text", "text": "Describe this image:"},
        {
            "type": "image",
            "uri": myfile.uri,
            "mime_type": myfile.mime_type,
            "resolution": "high"
        }
    ]
)
print(interaction.output_text)
```

JavaScript:

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({});

async function main() {
  const myfile = await ai.files.upload({
    file: "path/to/image.jpg",
    config: { mimeType: "image/jpeg" },
  });

  const interaction = await ai.interactions.create({
    model: "gemini-helium",
    input: [
      { type: "text", text: "Describe this image:" },
      {
        type: "image",
        uri: myfile.uri,
        mime_type: myfile.mimeType,
        resolution: "high"
      }
    ],
  });
  console.log(interaction.output_text);
}

await main();
```

REST:

```bash
# First upload the file using the Files API, then use the URI:
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H 'Content-Type: application/json' \
  -H "Api-Revision: 2026-05-20" \
  -d '{
    "model": "gemini-helium",
    "input": [
      {"type": "text", "text": "Describe this image:"},
      {
        "type": "image",
        "uri": "YOUR_FILE_URI",
        "mime_type": "image/jpeg",
        "resolution": "high"
      }
    ]
  }'
```

## Options / Props

Available resolution values:

| Value | Description |
|---|---|
| `unspecified` | The default setting. The token count for this level varies significantly between Gemini 4/3 and earlier Gemini models. |
| `low` | Lower token count, faster processing and lower cost, but less detail. |
| `medium` | A balance between detail, cost, and latency. |
| `high` | Higher token count, more detail, at the expense of increased latency and cost. |
| `ultra_high` | (Per content item only) Highest token count, required for specific use cases such as computer use. |

Approximate token counts, Gemini 4 and Gemini 3 models:

| MediaResolution | Image | Video | Audio | PDF |
|---|---|---|---|---|
| `unspecified` (Default) | 1120 | 70 | 25 (per second) | 560 |
| `low` | 280 | 70 | 25 (per second) | 280 + Native Text |
| `medium` | 560 | 70 | 25 (per second) | 560 + Native Text |
| `high` | 1120 | 280 | 25 (per second) | 1120 + Native Text |
| `ultra_high` | 2240 | N/A | N/A | N/A |

Recommended settings:

| Media Type | Recommended Setting | Max Tokens | Usage Guidance |
|---|---|---|---|
| Images | `high` | 1120 | Recommended for most image analysis tasks to ensure maximum quality. |
| PDFs | `medium` | 560 | Optimal for document understanding; quality typically saturates at `medium`. Increasing to `high` rarely improves OCR results for standard documents. |
| Video (General) | `low` (or `medium`) | 70 (per frame) | For video, `low` and `medium` are treated identically (70 tokens) to optimize context usage. |
| Video (Text-heavy) | `high` | 280 (per frame) | Required only for dense text (OCR) or small details within video frames. |
| Audio | `unspecified` (Default) | 25 (per second) | Fixed rate of 25 tokens per second across all resolution settings. |

## Notes

- Setting `resolution` on individual content items is supported on Gemini 4 and Gemini 3 models; levels can be mixed in a single request (for example `high` for a complex diagram and `low` for a simple contextual image).
- Exact token counts depend on both the media type and the model version. `high` provides the optimal performance for most use cases. Always test the impact of different settings.
- `ultra_high` is only available for per content item setting; recommended for computer use or where testing shows a clear enhancement over `high`.
- Relationship with video processing: `media_resolution` controls the resolution of each frame (tokens per frame); `processing` / `media_processing` controls which content from the video is loaded into context. Both can be set on the same video input (for example agentic processing with low media resolution).
- In the Interactions OpenAPI the `MediaResolution` enum is `low` / `medium` / `high` / `ultra_high`; `unspecified` in the tables above means omitting the `resolution` field. `ImageContent`, `VideoContent` and `DocumentContent` carry a `resolution` field; audio has none. In the Interactions API the per-item field is `resolution`; `media_resolution` is the name of the setting.
- Some other pages give different fixed rates (audio 32 tokens/s, 258 tokens per small image or image tile, 66/258 tokens per video frame); the source pages do not reconcile them. For PDFs, the document processing guide gives a flat 258 tokens per page for Gemini 2.5 models only, and the per-level counts above for Gemini 4 and Gemini 3.
- Page also has Java, Go and C# examples; not reproduced here.
- API availability: Interactions API (per-content-item `resolution`).
- Source: https://aistudio.google.com/docs/media-resolution (fetched 2026-12-23).

## Related

- [video-understanding](./video-understanding.md)
- [image-understanding](./image-understanding.md)
- [document-processing](./document-processing.md)
- [tokens](./tokens.md)
