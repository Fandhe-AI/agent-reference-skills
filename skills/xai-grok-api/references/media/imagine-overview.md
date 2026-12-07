---
source: https://docs.grok.com/developers/model-capabilities/imagine
---

# Image & video overview

The image & video API generates and edits images and videos with Grok image & video models: image generation, image editing with up to 5 reference images, video generation from text or still images, video editing, and more.

## Signature / Usage

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A collage of London landmarks in a stenciled street‑art style"
  }'
```

## Notes

- Image generation uses flat per-image pricing regardless of prompt length. Each generated image incurs a fixed fee. Image edits are billed for both the input image and the generated output image. Video generation uses per-second pricing where both duration and resolution affect the total cost. See https://docs.grok.com/developers/pricing#imagine-api-pricing.
- Image generation: up to 10 images per request; configurable aspect ratio, resolution, and response format.
- Image editing: provide a public image URL or base64-encoded data URI plus a natural-language change; multi-image editing supports up to 5 source images in one request.
- Video requests are asynchronous: start a request, poll with the returned request ID, and use the completed video URL when ready. The xAI SDK and AI SDK handle polling for you.
- Capability map: Multi-Image Editing (up to 5 sources), Video Generation (up to 15s), Video Editing (`grok-imagine-video`), Reference-to-Video (up to 14 reference images and 3 voice references on `grok-imagine-video-1.5`, pin first / last / mid-video frames), Video Extension, Files API integration.
- This is the xAI Grok API (`https://api.x.ai/v1`, OpenAI-compatible); not Groq, and distinct from the OpenAI Images / Sora APIs (openai-images-video) and Google Gemini / Veo (google-gemini-api).
- Source: https://docs.grok.com/developers/model-capabilities/imagine (retrieved 2026-12-07)

## Related

- [Image generation](./image-generation.md)
- [Image editing](./image-editing.md)
- [Multi-image editing](./multi-image-editing.md)
- [Video overview](./video-overview.md)
- [Video generation](./video-generation.md)
- [Video editing](./video-editing.md)
- [Reference-to-video](./video-reference-to-video.md)
- [Video extension](./video-extension.md)
- [Files API integration](./imagine-files.md)
