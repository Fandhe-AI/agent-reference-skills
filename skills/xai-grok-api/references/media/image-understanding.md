---
source: https://docs.grok.com/developers/model-capabilities/images/understanding
---

# Image understanding

Some models allow images in the input. The model considers the image context when generating the response.

## Signature / Usage

The request is like a text-only prompt, except `content` is a list of objects:

```json
[
  {
    "role": "user",
    "content": [
      {
        "type": "input_image",
        "image_url": "data:image/jpeg;base64,<base64_image_string>"
      },
      {
        "type": "input_text",
        "text": "What is in this image?"
      }
    ]
  }
]
```

The `image_url` value can also be a public URL on the Internet instead of a base64 data URL.

```bash
curl https://api.x.ai/v1/responses \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -m 3600 \
  -d '{
    "model": "grok-4.7",
    "input": [
      {
        "role": "user",
        "content": [
          {
            "type": "input_image",
            "image_url": "https://science.nasa.gov/wp-content/uploads/2023/09/web-first-images-release.png",
            "detail": "high"
          },
          {
            "type": "input_text",
            "text": "What'\''s in this image?"
          }
        ]
      }
    ]
  }'
```

```python
import os
from xai_sdk import Client
from xai_sdk.chat import user, image

client = Client(
    api_key=os.getenv("XAI_API_KEY"),
    timeout=3600,
)

image_url = "https://science.nasa.gov/wp-content/uploads/2023/09/web-first-images-release.png"
chat = client.chat.create(model="grok-4.7")
chat.append(
    user(
        "What's in this image?",
        image(image_url=image_url, detail="high"),
    )
)

response = chat.sample()
print(response)

# The response ID that can be used to continue the conversation later

print(response.id)
```

## Options / Props

### Image input general limits

| Limit | Value |
|-------|-------|
| Maximum image size | 25 MiB per image |
| Maximum number of images | no fixed limit |
| Supported image file types | JPEG, PNG, WebP, and ICO |
| Minimum image size | both width and height at least 8 pixels, and at least 512 pixels in total (for example, 16×32 or 23×23) |
| Image URLs | must use `https://`, be publicly reachable and download within 5 seconds |
| Input order | any image/text input order is accepted (e.g. text prompt can precede image prompt) |

## Notes

- The same request also works through the OpenAI SDK (`client.responses.create` with `input_image` / `input_text`, `detail: "high"`) and the AI SDK (`type: 'file'`, `mediaType: 'image/png'`); see the official page for those variants.
- This page covers images as chat/Responses input (understanding); generating images is in the image generation page. It is the xAI Grok API, not Groq, and not the OpenAI vision or Gemini image-understanding APIs.
- Source: https://docs.grok.com/developers/model-capabilities/images/understanding (retrieved 2026-12-07)

## Related

- [Image generation](./image-generation.md)
- [Image editing](./image-editing.md)
