---
source: https://docs.grok.com/developers/model-capabilities/video/extension
---

# Video extension

Extend an existing video by providing a source video and a text prompt describing what should happen next. The result is a single video that picks up seamlessly from the last frame of the input.

## Signature / Usage

Adapted (not in the official docs): The URL is double-quoted and the variable written as `${...}`, so a value taken from an API response is not word-split or glob-expanded.

```bash
# Start the video extension request
REQUEST_ID=$(curl -s -X POST https://api.x.ai/v1/videos/extensions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-video",
    "prompt": "The shot pans to an over the shoulder perspective. Calm controlled scene.",
    "duration": 10,
    "video": {"url": "<VIDEO_URL>"}
  }' | jq -r '.request_id')

# Poll until the video is ready
while true; do
  RESULT=$(curl -s "https://api.x.ai/v1/videos/${REQUEST_ID}" \
    -H "Authorization: Bearer $XAI_API_KEY")
  STATUS=$(echo "$RESULT" | jq -r '.status')
  if [ "$STATUS" = "done" ]; then
    echo "$RESULT" | jq -r '.video.url'
    break
  elif [ "$STATUS" = "failed" ] || [ "$STATUS" = "expired" ]; then
    echo "Request $STATUS"; echo "$RESULT" | jq .
    break
  fi
  sleep 5
done
```

```python
import os
import xai_sdk

client = xai_sdk.Client(api_key=os.getenv("XAI_API_KEY"))

response = client.video.extend(
    prompt="The shot pans to an over the shoulder perspective. Calm controlled scene.",
    model="grok-imagine-video",
    video_url="<VIDEO_URL>",
    duration=10,
)

print(response.url)
```

## Options / Props

| Requirement | Value |
|-------------|-------|
| Model | `grok-imagine-video` |
| Source video | `.mp4` with a supported codec such as H.264, H.265, or AV1 |
| Source length | **2–15 seconds** |
| Extension length (`duration`) | **2–10 seconds**; default 6 |
| Output | Same aspect ratio and resolution as the source, capped at **720p** |
| `aspect_ratio`, `resolution` | Not supported |

## Notes

- `duration` controls the length of the extended portion only. A 10 s input with `duration` 5 returns a 15 s video.
- The source video can be a public URL, a base64-encoded data URI, or a `file_id` from the Files API.
- REST: `POST /v1/videos/extensions` returns a `request_id`; poll `GET /v1/videos/{request_id}` until `status` is `done`. Python SDK: `client.video.extend()` polls for you. AI SDK: set `providerOptions.xai.mode` to `"extend-video"` and pass the source in `providerOptions.xai.videoUrl`; result URL is `providerMetadata.xai.videoUrl`.
- To change what happens inside a video instead of continuing it, see video editing.
- Adapted from the official docs: the `curl` URL that expands a shell variable holding an ID is double-quoted (`"https://...${REQUEST_ID}"` form), so a value taken from an API response is not word-split or glob-expanded.
- Source: https://docs.grok.com/developers/model-capabilities/video/extension (retrieved 2026-12-07)

## Related

- [Video generation](./video-generation.md)
- [Video editing](./video-editing.md)
- [Image-to-video](./video-image-to-video.md)
