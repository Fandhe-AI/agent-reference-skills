---
source: https://docs.grok.com/developers/model-capabilities/video/reference-to-video
---

# Reference-to-video

Provide reference images, a preset voice, or both to guide the generated video. Images incorporate specific people, objects, clothing, or other visual elements without locking the first frame (unlike image-to-video). Useful for virtual try-on, product placement, and stories with recurring characters. On `grok-imagine-video-1.5` you can also pick the voice, pin the first or last frame, and pin frames at chosen moments (keyframes).

## Signature / Usage

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.video.generate(
    prompt="slow zoom in on the white fashion runway stage. then, the model from <IMAGE_0> walks in from the back of the shot from the white opening, and gracefully walk out onto the front of the white stage platform. they wear the shirt from <IMAGE_1> and black flared jeans. they look dramatically at the camera. high quality slow motion shot. fun, playful. skin pores. highly detailed faces. perfect shot. they reach the end of the runway and look at the camera as the camera slowly zooms. subtle smile.",
    model="grok-imagine-video-1.5",
    reference_image_urls=[
        "<IMAGE_URL_1>",
        "<IMAGE_URL_2>",
        "<IMAGE_URL_3>",
    ],
    duration=10,
    aspect_ratio="16:9",
    resolution="720p",
)

print(response.url)
```

### Reference audio

```bash
REQUEST_ID=$(curl -s -X POST https://api.x.ai/v1/videos/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-video-1.5",
    "prompt": "The person from <IMAGE_0> presents the product from <IMAGE_1> on the set from <IMAGE_2>, speaking with the voice from <AUDIO_0>. A second speaker with the voice from <AUDIO_1> replies.",
    "reference_images": [
      {"url": "<IMAGE_URL_1>"},
      {"url": "<IMAGE_URL_2>"},
      {"url": "<IMAGE_URL_3>"}
    ],
    "reference_audios": [
      {"voice_id": "eve"},
      {"voice_id": "leo"}
    ],
    "duration": 8,
    "aspect_ratio": "9:16",
    "resolution": "720p"
  }' | jq -r '.request_id')
```

### First & last frame

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.video.generate(
    prompt="The camera dollies from the sunlit doorway to the window, settling on the closing frame.",
    model="grok-imagine-video-1.5",
    image_url="<FIRST_FRAME_URL>",
    last_frame_url="<LAST_FRAME_URL>",
    duration=8,
    aspect_ratio="16:9",
    resolution="720p",
)

print(response.url)
```

### Keyframes

```json
"keyframes": [
  {"image": {"url": "<KEYFRAME_URL_1>"}, "timestamp_s": 2.0},
  {"image": {"url": "<KEYFRAME_URL_2>"}, "timestamp_s": 4.0}
]
```

## Options / Props

| Limit | Value |
|-------|-------|
| Reference images | Up to **14** per request on `grok-imagine-video-1.5`; up to **7** on `grok-imagine-video` |
| Voice references | Up to **3** per request on `grok-imagine-video-1.5`, preset voices selected by `voice_id` |
| Pinned frames | `grok-imagine-video-1.5` only: `image` as the first frame alongside references, `last_frame`, and up to **4** `keyframes` |
| Required input | At least one reference image, voice, `last_frame`, or `keyframes` entry |
| Duration | Up to **15 seconds** on `grok-imagine-video-1.5`; up to **10 seconds** on `grok-imagine-video` |
| Resolution | Up to **720p** |

### First & last frame request shapes

| Request shape | Result |
|---------------|--------|
| `image` + `last_frame` | Pinned first and last frame. The model interpolates between the two. |
| `last_frame` only | Pinned last frame. The model generates the opening and lands on the pinned image. |
| `last_frame` + `reference_images` / `reference_audios` | Pinned last frame with reference guidance. Add `image` to pin the first frame as well. |

| Pin | REST | Python SDK | Vercel AI SDK |
|-----|------|------------|---------------|
| First frame | `image` | `image_url` or `image_file_id` | `frameImages` entry with `frameType: "first_frame"` |
| Last frame | `last_frame` | `last_frame_url` or `last_frame_file_id` | `frameImages` entry with `frameType: "last_frame"` |

### Keyframe constraints

| Constraint | Detail |
|------------|--------|
| Count | At most 4 keyframes per request. |
| Timing | `timestamp_s` must fall strictly inside the clip: greater than 0 and less than `duration`. |
| Spacing | Anchors snap to a 1/3-second grid. Two keyframes that round to the same slot are rejected, so keep them at least 1/3 s apart. |
| Inputs | Each `image` accepts the same URL, data-URI, and `file_id` shapes as image-to-video. |

| Field | REST | Python SDK | Vercel AI SDK |
|-------|------|------------|---------------|
| List | `keyframes` | `keyframes` | `providerOptions.xai.keyframes` |
| Image | `image` object | `image_url` or `image_file_id` | `imageUrl` |
| Time in seconds | `timestamp_s` | `timestamp` | `timestampSeconds` |
| Endpoints | `image`, `last_frame` | `image_url`, `last_frame_url` | `frameImages` |

## Notes

- Each reference image can be a public HTTPS URL, a base64-encoded data URI, or a `file_id` from the Files API; kinds can be mixed in one request.
- Vercel AI SDK: set `providerOptions.xai.mode` to `"reference-to-video"` and pass images with `providerOptions.xai.referenceImageUrls`. The `frameImages` / keyframe AI SDK options need `@ai-sdk/xai` 5.0.8 or later.
- With many references, give each one a single role and a fixed place in the scene, keep the cast small, and keep props static.
- Refer to reference images in the prompt by position: `<IMAGE_0>`, `<IMAGE_1>`, and so on. If `image` also pins the first frame, it takes `<IMAGE_0>` and references start at `<IMAGE_1>`.
- `reference_audios` entries name a built-in voice by `voice_id` from the same roster as Text to Speech (e.g. `{"voice_id": "eve"}`); identifiers are case-insensitive; an unknown one returns `400` with the list of available voices. Tag voices in the prompt as `<AUDIO_0>`, `<AUDIO_1>`, `<AUDIO_2>`. Voice references from your own audio files are available to trusted partners on request.
- `last_frame` pins the exact last frame; the video ends arriving on that image. `prompt` is optional in every first & last frame request. `last_frame` uses the same URL / data-URI / `file_id` shapes as image-to-video.
- Keyframes pin images at `timestamp_s` inside the clip; endpoints keep their own fields (`image`, `last_frame`); combine with `reference_images` / `reference_audios`. To loop a clip, pass the same image as `image` and `last_frame`. Pins work best when they share a scene: generate one still, then make the others with image editing. A Python SDK entry is `{"image_url": "<KEYFRAME_URL_1>", "timestamp": 2.0}`.
- Source: https://docs.grok.com/developers/model-capabilities/video/reference-to-video (retrieved 2026-12-07)

## Related

- [Video generation](./video-generation.md)
- [Image-to-video](./video-image-to-video.md)
- [Video editing](./video-editing.md)
- [Text to speech](./text-to-speech.md)
- [Files API inputs](./imagine-files-inputs.md)
