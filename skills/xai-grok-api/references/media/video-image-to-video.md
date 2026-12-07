---
source: https://docs.grok.com/developers/model-capabilities/video/image-to-video
---

# Image-to-video

Transform a still image into a video by providing a source image along with an optional prompt. The model animates the image content based on your instructions. On `grok-imagine-video-1.5`, image-to-video supports native 1080p.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/model-capabilities/imagine (the official image-to-video page has no code):

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.video.generate(
    prompt="Make the water crash down and slowly pan out the camera",
    model="grok-imagine-video-1.5",
    image_url="https://docs.x.ai/assets/api-examples/video/waterfall-still.png",
    duration=12,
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

- Sending `image` alone is image-to-video. Combining it with `last_frame`, `keyframes`, or `reference_images` is reference-to-video with that image as the pinned first frame.
- In the Vercel AI SDK, `prompt` accepts an object with `image` and `text` fields. `image` can be a URL string, base64-encoded string, `Uint8Array`, `ArrayBuffer`, or `Buffer`.
- Output always matches the still's aspect ratio; `aspect_ratio` is ignored.
- Source: https://docs.grok.com/developers/model-capabilities/video/image-to-video (retrieved 2026-12-07)

## Related

- [Video generation](./video-generation.md)
- [Reference-to-video](./video-reference-to-video.md)
- [Video editing](./video-editing.md)
- [Files API inputs](./imagine-files-inputs.md)
