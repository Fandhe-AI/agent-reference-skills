---
source: https://docs.grok.com/developers/model-capabilities/video/overview
---

# Video overview

Grok video models turn a set of references, a still image, an existing clip, or a prompt into video with generated audio. Requests are asynchronous: submit, poll with the returned `request_id`, then download the clip. The xAI SDK and the Vercel AI SDK poll for you.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/model-capabilities/video/generation (the official overview page has no code):

```bash
curl -X POST https://api.x.ai/v1/videos/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-video-1.5",
    "prompt": "A glowing crystal-powered rocket launching from Mars"
  }'
```

## Options / Props

### Capabilities and specifications

| Capability | `grok-imagine-video-1.5` | `grok-imagine-video-1.5-lite` | `grok-imagine-video` |
| --- | --- | --- | --- |
| Text-to-video | Yes: Up to 1080p, native | Yes: Up to 1080p, upscaled from 720p | Yes: Up to 720p |
| Image-to-video | Yes: Up to 1080p, native | Yes: Up to 1080p, upscaled from 720p | Yes: Up to 720p |
| Reference images | Yes: Up to 14 images, 15 s, 720p | Not supported | Yes: Up to 7 images, 10 s, 720p |
| Voice references | Yes: Up to 3 voices | Not supported | Not supported |
| First & last frame | Yes | Not supported | Not supported |
| Keyframes | Yes: Up to 4 mid-video frames | Not supported | Not supported |
| Video editing | Not supported | Not supported | Yes: Source up to 8.7 s |
| Video extension | Not supported | Not supported | Yes: Adds 2–10 s |
| Duration | Yes: 1–15 s | Yes: 1–15 s | Yes: 1–15 s |
| Resolution | Yes: 480p, 720p, 1080p | Yes: 480p, 720p, 1080p | Yes: 480p, 720p |
| Aspect ratio | Yes: 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 21:9, 5:2 | Yes: 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 21:9, 5:2 | Yes: 1:1, 16:9, 9:16, 4:3, 3:4, 3:2, 2:3, 21:9, 5:2 |
| Image-to-video aspect ratio | Yes: Automatic: matches the input image | Yes: Automatic: matches the input image | Yes: Automatic: matches the input image |
| Audio | Yes: Native audio with lip-synced speech | Yes: Native audio with lip-synced speech | Yes: Generated audio |

## Notes

- Capabilities and specifications: Per-second prices by resolution are listed on the Models page.
- `grok-imagine-video-1.5` generates lip-synced speech, renders text-to-video and image-to-video at native 1080p, takes up to 14 reference images and 3 voice references, and pins first, last, and mid-video frames, in clips up to 15 seconds. `grok-imagine-video-1.5-lite` does text-to-video and image-to-video with lip-synced speech at the lowest price per second, reaching 1080p by upscaling 720p. Recommended: `-lite` for simple videos, `grok-imagine-video-1.5` when you need references, voices, pinned frames, or native 1080p.
- Reference-to-video: reference images supply characters, products, and locations without fixing the first frame (up to 14 on `grok-imagine-video-1.5`, 7 on `grok-imagine-video`). `reference_audios` gives up to three characters a preset voice; voice references from your own audio files are available to trusted partners on request.
- First, key, last frames (`grok-imagine-video-1.5`): `image` sets the first frame, `last_frame` the last, up to four `keyframes` pin frames at timestamps. Pass the same image as `image` and `last_frame` to make a loop.
- Image-to-video: the still passed as `image` becomes the first frame; output always matches its aspect ratio; `aspect_ratio` is ignored.
- Text-to-video: describe the shot, including camera movement, lighting, and sound. On the 1.5 models the model renders a first frame from the prompt, then animates it.
- Video editing: send a clip and an instruction to `grok-imagine-video`; say what must stay the same.
- xAI Grok API; unrelated to OpenAI Sora (openai-images-video) and Google Veo (google-gemini-api).
- Source: https://docs.grok.com/developers/model-capabilities/video/overview (retrieved 2026-12-07)

## Related

- [Video generation](./video-generation.md)
- [Image-to-video](./video-image-to-video.md)
- [Reference-to-video](./video-reference-to-video.md)
- [Video editing](./video-editing.md)
- [Video extension](./video-extension.md)
