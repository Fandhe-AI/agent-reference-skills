---
source: https://docs.grok.com/developers/model-capabilities/video/editing
---

# Video editing

Edit an existing video by providing a source video along with your prompt. The model understands the video content and applies your requested changes.

## Signature / Usage

```python
import os
import asyncio
import xai_sdk

async def edit_concurrently():
    client = xai_sdk.AsyncClient(api_key=os.getenv("XAI_API_KEY"))

    source_video = "https://media.x.ai/v1/docs/i2v-portrait-wave-4cb4c17c.mp4"

    prompts = [
        "Give the woman a silver necklace",
        "Change the color of the woman's outfit to red",
        "Give the woman a wide-brimmed black hat",
    ]

    tasks = [
        client.video.generate(
            prompt=prompt,
            model="grok-imagine-video",
            video_url=source_video,
        )
        for prompt in prompts
    ]

    results = await asyncio.gather(*tasks)

    for prompt, result in zip(prompts, results):
        print(f"{prompt}: {result.url}")

asyncio.run(edit_concurrently())
```

## Options / Props

| Requirement | Value |
|-------------|-------|
| Model | `grok-imagine-video` |
| Source video | `.mp4` with a supported codec such as H.264, H.265, or AV1 |
| Source length | Up to **8.7 seconds** |
| Output | Same duration, aspect ratio, and resolution as the source, capped at **720p** |
| `duration`, `aspect_ratio`, `resolution` | Not supported |

## Notes

- The source video can be a public URL, a base64-encoded data URI, or a `file_id` from the Files API.
- `grok-imagine-video` applies the described change and keeps everything else as close to the source as it can; say what must stay the same.
- Vercel AI SDK: set `providerOptions.xai.mode` to `"edit-video"` and pass `providerOptions.xai.videoUrl`; `duration`, `aspectRatio`, and `resolution` are ignored. The AI SDK variant on the official page runs the same three prompts with `Promise.all`.
- The REST endpoint is `/v1/videos/edits` with a `video` field.
- Source: https://docs.grok.com/developers/model-capabilities/video/editing (retrieved 2026-12-07)

## Related

- [Video generation](./video-generation.md)
- [Video extension](./video-extension.md)
- [Files API inputs](./imagine-files-inputs.md)
