---
source: https://docs.grok.com/developers/model-capabilities/video/generation
---

# Video generation

Generate videos from text prompts with Grok video models. Configurable duration, aspect ratio, and resolution; the SDK handles asynchronous polling automatically. On `grok-imagine-video-1.5`, text-to-video supports native 1080p. For simple videos, `grok-imagine-video-1.5-lite` has the lowest price per second.

## Signature / Usage

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.video.generate(
    prompt="A glowing crystal-powered rocket launching from the red dunes of Mars, ancient alien ruins lighting up in the background as it soars into a sky full of unfamiliar constellations",
    model="grok-imagine-video-1.5",
    duration=10,
    aspect_ratio="16:9",
    resolution="720p",
)

print(response.url)
```

### How it works (REST)

Video generation is two steps: Start (receive a `request_id`), then Poll until ready. The xAI SDK's `generate()` and `extend()` do this for you.

```bash
curl -X POST https://api.x.ai/v1/videos/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-video-1.5",
    "prompt": "A glowing crystal-powered rocket launching from Mars"
  }'
```

```json
{"request_id": "d97415a1-5796-b7ec-379f-4e6819e08fdf"}
```

```bash
curl -X GET "https://api.x.ai/v1/videos/{request_id}" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

| Status | Description |
|--------|-------------|
| `pending` | Video is still being generated |
| `done` | Video is ready |
| `failed` | Video generation failed |

```json
{
  "status": "done",
  "video": {
    "url": "https://vidgen.x.ai/.../video.mp4",
    "duration": 8,
    "respect_moderation": true
  },
  "model": "grok-imagine-video-1.5"
}
```

### Audio

Generated videos include an audio track by default, with lip-synced speech on `grok-imagine-video-1.5` and `grok-imagine-video-1.5-lite`. Pass `generate_audio=False` to request a silent video:

```bash
curl -X POST https://api.x.ai/v1/videos/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-video-1.5",
    "prompt": "A paper boat drifting down a rain-soaked street",
    "generate_audio": false
  }'
```

### Customize polling behavior

| Python SDK | AI SDK (`providerOptions.xai`) | Description | Default |
|-----------|-------------|-------------|---------|
| `timeout` | `pollTimeoutMs` | Maximum time to wait for the video to complete | 10 minutes |
| `interval` | `pollIntervalMs` | Time between status checks | 1 second (Python), 5 seconds (AI SDK) |

```python
import os
from datetime import timedelta
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.video.generate(
    prompt="Epic cinematic drone shot flying through mountain peaks",
    model="grok-imagine-video-1.5",
    duration=15,
    timeout=timedelta(minutes=15),  # Wait up to 15 minutes
    interval=timedelta(seconds=5),  # Check every 5 seconds
)

print(response.url)
```

If the video isn't ready within the timeout, the Python SDK raises a `TimeoutError` and the AI SDK aborts via its `AbortSignal`.

### Handle polling manually

Use `start()` / `extend_start()` to initiate and `get()` to check status.

```python
import os
import time
import xai_sdk
from xai_sdk.proto import deferred_pb2

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

# Start the generation request
start_response = client.video.start(
    prompt="A cat lounging in a sunbeam, tail gently swishing",
    model="grok-imagine-video-1.5",
    duration=5,
)

print(f"Request ID: {start_response.request_id}")

# Poll for results
while True:
    result = client.video.get(start_response.request_id)
    
    if result.status == deferred_pb2.DeferredStatus.DONE:
        print(f"Video URL: {result.response.video.url}")
        break
    elif result.status == deferred_pb2.DeferredStatus.FAILED:
        print("Video generation failed")
        break
    elif result.status == deferred_pb2.DeferredStatus.PENDING:
        print("Still processing...")
        time.sleep(5)
```

| Proto Value | Description |
|-------------|-------------|
| `deferred_pb2.DeferredStatus.PENDING` | Video is still being generated |
| `deferred_pb2.DeferredStatus.DONE` | Video is ready |
| `deferred_pb2.DeferredStatus.FAILED` | Video generation failed |

### Error handling

SDK `generate()` / `extend()` failures raise `VideoGenerationError` (import from `xai_sdk.video`).

```python
import os
import xai_sdk
from xai_sdk.video import VideoGenerationError

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

try:
    response = client.video.generate(
        prompt="A cat lounging in a sunbeam, tail gently swishing",
        model="grok-imagine-video-1.5",
        duration=5,
    )
    print(response.url)
except VideoGenerationError as e:
    print(f"Generation failed [{e.code}]: {e.message}")
except TimeoutError:
    print("Generation timed out — try increasing the timeout or simplifying the prompt")
```

| Attribute | Type | Description |
|-----------|------|-------------|
| `code` | `str` | An error code identifying the failure reason |
| `message` | `str` | A human-readable message describing the failure |

When polling manually, a failed generation returns `status: "failed"` with an `error` object:

```json
{
  "status": "failed",
  "error": {
    "code": "invalid_argument",
    "message": "Prompt cannot be empty. Please provide a prompt."
  }
}
```

| Code | Meaning | What to do |
|------|---------|------------|
| `invalid_argument` | The request input is invalid, such as an unsupported duration, an invalid image or video input, a prompt that is too long, conflicting request modes, or content blocked by moderation. | Fix the request parameters or input media, then submit a new request. |
| `permission_denied` | The API key or team does not have permission for the requested video operation. | Confirm the API key belongs to the right team and that the team has access to the requested capability. |
| `failed_precondition` | The requested operation is not available for the selected model or settings, such as video editing, video extension, or a requested resolution that the model cannot process. | Change the model, mode, resolution, or other request settings. |
| `service_unavailable` | Video generation is temporarily overloaded. | Retry the request later. |
| `internal_error` | The service could not complete the generation because of an internal failure. | Retry the request. If the error persists, contact SpaceXSI support with the `request_id`. |

### Response details

```python
if response.respect_moderation:
    print(response.url)
else:
    print("Video filtered by moderation")

print(f"Duration: {response.duration} seconds")
print(f"Model: {response.model}")
```

### Concurrent requests

```python
import os
import asyncio
import xai_sdk

async def generate_concurrently():
    client = xai_sdk.AsyncClient(api_key=os.getenv("XAI_API_KEY"))

    prompts = [
        "A cat sitting on a sunlit windowsill, tail gently swishing.",
        "A dog sprinting through a field of tall grass at golden hour.",
        "A hummingbird hovering near a red flower in slow motion.",
    ]

    tasks = [
        client.video.generate(
            prompt=prompt,
            model="grok-imagine-video-1.5",
            duration=5,
        )
        for prompt in prompts
    ]

    results = await asyncio.gather(*tasks)

    for prompt, result in zip(prompts, results):
        print(f"{prompt}: {result.url}")

asyncio.run(generate_concurrently())
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| duration | integer | 1 to 15 seconds; default 8. Reference-to-video on `grok-imagine-video` allows up to 10 seconds. Not supported for video editing (keeps the original's duration, capped at 8.7 s) |
| aspect_ratio | string | `1:1`, `16:9` / `9:16` (default `16:9`), `4:3` / `3:4`, `3:2` / `2:3`, `21:9`, `5:2`. Ignored for image-to-video (matches input image); not supported for editing (matches input video) |
| resolution | string | `1080p` (Full HD), `720p` (HD), `480p` (standard definition, faster processing, default). Not supported for editing (matches input, capped at 720p) |
| generate_audio | boolean | `false` requests a silent video; audio track is on by default |

### Request modes

| Mode | REST API fields | AI SDK shape | Description |
|------|-----------------|--------------|-------------|
| Text-to-video | `prompt` only | `prompt: "..."` | Generates video from a text prompt alone. |
| Image-to-video | `prompt` + `image` | `prompt: { image, text }` | Generates video with the provided image as the starting frame. |
| Reference-to-video | `prompt` + `reference_images` or `reference_audios` | `prompt: "..."` + `providerOptions.xai.{ mode: "reference-to-video", referenceImageUrls }` | Generates video guided by reference images and/or a preset voice on `grok-imagine-video-1.5`. |
| First & Last frame | `last_frame`, optionally with `image` and/or `prompt` | REST body `last_frame` (no dedicated AI SDK field) | On `grok-imagine-video-1.5`, pins the exact last frame. Add `image` to also pin the first frame and interpolate between the two. `prompt` is optional whenever a frame is pinned. Can be combined with `reference_images` / `reference_audios`. |
| Keyframes | `keyframes` (up to 4 `{image, timestamp_s}` entries), optionally with `image`, `last_frame`, and/or `prompt` | REST body `keyframes` (no dedicated AI SDK field) | On `grok-imagine-video-1.5`, pins images at exact moments strictly inside the clip, on a 1/3-second grid. Combine with `image` / `last_frame` for the endpoints and with `reference_images` / `reference_audios` for guidance. |
| Edit-video | `/v1/videos/edits` + `video` | `prompt: "..."` + `providerOptions.xai.{ mode: "edit-video", videoUrl }` | Modifies an existing video based on the prompt. |
| Extend-video | `/v1/videos/extensions` + `video` | `prompt: "..."` + `providerOptions.xai.{ mode: "extend-video", videoUrl }` | Extends an existing video from its last frame. |

## Notes

- Source inconsistency: the REST reference (https://docs.grok.com/developers/rest-api-reference/inference/videos, retrieved 2026-12-07) says `prompt` is required for text-to-video and reference-to-video, while the video generation guide (https://docs.grok.com/developers/model-capabilities/video/generation, retrieved 2026-12-07) says that for `grok-imagine-video-1.5` `prompt` is optional for any request that includes `image`, `reference_images`, `last_frame`, or `keyframes` and required only for text-to-video. Send a `prompt` with reference-to-video requests to satisfy both.
- Request modes: Edit and extend use dedicated endpoints; generation modes share `/v1/videos/generations`:
- Source inconsistency: the overview table says the last frame and keyframes have "no dedicated AI SDK field", but the reference-to-video page lists `frameImages` (with `frameType: "first_frame"` / `"last_frame"`) and `providerOptions.xai.keyframes`, which need `@ai-sdk/xai` 5.0.8 or later. On older `@ai-sdk/xai` versions, send `last_frame` / `keyframes` through the REST API.
- On `grok-imagine-video-1.5` and `-lite`, text-to-video uses text-to-image then image-to-video under the hood: a first frame is generated from the prompt, then animated. You still make one request; the intermediate image is not returned.
- Generation is asynchronous and typically takes up to several minutes; time varies with prompt complexity, duration, resolution (1080p vs 480p), and editing (adds overhead).
- Videos are returned as temporary URLs; download or process promptly if you need a copy. In the AI SDK the URL is `providerMetadata.xai.videoUrl`.
- On `grok-imagine-video-1.5`, `image` combined with `reference_images`, `reference_audios`, `last_frame`, or `keyframes` is reference-to-video with a pinned first frame. `last_frame` or `keyframes` on their own are valid. `prompt` is optional for any request that includes `image`, `reference_images`, `last_frame`, or `keyframes`; required only for text-to-video. Classic `grok-imagine-video` rejects `last_frame` and `keyframes` and rejects combining `image` with reference inputs.
- Do not mix AI SDK `mode` values: each request supports exactly one of `"edit-video"`, `"extend-video"`, or `"reference-to-video"`; when omitted, the AI SDK uses standard generation.
- Authentication errors, missing models, and rate limits are returned synchronously as standard API errors before a video job is created, so they do not appear in `error.code` of a failed video result.
- xAI Grok API; unrelated to OpenAI Sora (openai-images-video) and Google Veo (google-gemini-api).
- Source: https://docs.grok.com/developers/model-capabilities/video/generation (retrieved 2026-12-07)

### Resolution by model

`grok-imagine-video-1.5` renders `1080p` natively for text-to-video and image-to-video; reference-to-video goes up to `720p`. `grok-imagine-video-1.5-lite` reaches 1080p for text-to-video and image-to-video by upscaling 720p. `grok-imagine-video` supports up to 720p.

## Related

- [Video overview](./video-overview.md)
- [Image-to-video](./video-image-to-video.md)
- [Reference-to-video](./video-reference-to-video.md)
- [Video editing](./video-editing.md)
- [Video extension](./video-extension.md)
- [Image generation](./image-generation.md)
