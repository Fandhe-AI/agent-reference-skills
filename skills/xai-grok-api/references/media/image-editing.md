---
source: https://docs.grok.com/developers/model-capabilities/images/editing
---

# Image editing

Edit an existing image by providing a source image along with your prompt. The model understands the image content and applies your requested changes.

## Signature / Usage

With the xAI SDK, use the same `sample()` method; just add the `image_url` parameter:

```bash
# Using a public URL as the source image
curl -X POST https://api.x.ai/v1/images/edits \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "Render this as a pencil sketch with detailed shading",
    "image": {
      "url": "https://docs.x.ai/assets/api-examples/images/style-realistic.png",
      "type": "image_url"
    }
  }'
```

```python
import base64
import xai_sdk

client = xai_sdk.Client()

# Load image from file and encode as base64
with open("photo.png", "rb") as f:
    image_data = base64.b64encode(f.read()).decode("utf-8")

response = client.image.sample(
    prompt="Render this as a pencil sketch with detailed shading",
    model="grok-imagine-image-2.0",
    image_url=f"data:image/png;base64,{image_data}",
)

print(response.url)
```

## Options / Props

| Source image kind | Description |
|-------------------|-------------|
| public URL | A public URL pointing to an image |
| base64 data URI | e.g., `data:image/jpeg;base64,...` |
| `file_id` | A `file_id` from the Files API |

## Notes

- The OpenAI SDK's `images.edit()` method is not supported for image editing because it uses `multipart/form-data`, while the Grok API requires `application/json`. Use the xAI SDK, Vercel AI SDK, or direct HTTP requests instead.
- Multi-turn editing: chain multiple edits by using each output as the input for the next; start with a base image and progressively add details, adjust styles, or make corrections.
- Style transfer: `grok-imagine-image-2.0` supports a wide range of visual styles, from ultra-realistic photography to anime, oil paintings, and pencil sketches; describe the desired aesthetic in the prompt.
- xAI Grok API, not Groq; not the OpenAI `images.edit` multipart API (openai-images-video).
- Source: https://docs.grok.com/developers/model-capabilities/images/editing (retrieved 2026-12-07)

## Related

- [Image generation](./image-generation.md)
- [Multi-image editing](./multi-image-editing.md)
- [Image prompting guide](./image-prompting-guide.md)
- [Files API inputs](./imagine-files-inputs.md)
