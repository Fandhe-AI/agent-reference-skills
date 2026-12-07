---
source: https://docs.grok.com/developers/sdk/typescript/images-and-video
---

# Video generation

Video generation runs asynchronously. `client.videos.generate()` starts the job and returns a `request_id`, and `client.videos.wait()` polls until completion.

## Signature / Usage

```typescript
const { request_id } = await client.videos.generate({
  model: 'grok-imagine-video-1.5',
  prompt: 'A paper boat drifting down a rain-soaked street',
  duration: 8,
  aspect_ratio: '16:9',
  resolution: '720p',
});

const result = await client.videos.wait(request_id);
if (result.status === 'done') {
  console.log(result.video?.url);
  console.log(result.usage?.cost_usd);
} else {
  console.error(result.status, result.error?.code, result.error?.message);
}
```

```typescript
import { openAsBlob } from 'node:fs';

const { request_id } = await client.videos.generate({
  model: 'grok-imagine-video-1.5',
  prompt: 'Make the water crash down and slowly pan out the camera',
  image: await openAsBlob('./waterfall.png'),
});
```

```typescript
import { openAsBlob } from 'node:fs';

const edit = await client.videos.edit({
  model: 'grok-imagine-video',
  prompt: 'Give the woman a silver necklace',
  video: await openAsBlob('portrait.mp4'),
});

const extension = await client.videos.extend({
  model: 'grok-imagine-video',
  prompt: 'The camera slowly zooms out to reveal the city skyline',
  video: { file_id: 'file_abc123' },
  duration: 6,
});
```

## Notes

- `wait()` resolves once the status leaves `'pending'` (`'done'`, `'failed'`, or `'expired'`). Failed jobs include `result.error` with a `code` and `message`. If `video.respect_moderation` is `false`, the video did not pass moderation and no URL is returned. Video URLs are temporary, so download outputs promptly.
- By default, `wait()` polls every 5 seconds for up to 10 minutes. Pass `interval` and `timeout` in milliseconds, or an `AbortSignal` in `signal`. Both durations are capped at 24 hours. A timeout rejects with `TimeoutError` and lets you call `wait()` again. Timing out or aborting stops local polling only; it does not cancel the remote job. `client.videos.get(request_id)` checks status once.
- To animate a still frame, pass `image` (and optionally `last_frame`). `image`, `last_frame`, `reference_images`, and keyframe images accept a public URL, data URL, `file_id`, `Blob`, or `File`.
- Models that support reference-to-video also accept up to three `reference_audios`: a preset voice such as `{ voice_id: 'ara' }` or an audio clip up to 15 seconds as `{ url }`, `Blob`, or `File`. The SDK detects WAV or MP3 from leading bytes when a `Blob` or `File` has no MIME type.
- `client.videos.edit()` and `client.videos.extend()` (from the last frame) both return a `request_id` for `wait()`. The source `video` must be an MP4 provided as a URL, data URL, `file_id`, `Blob`, or `File`. For extensions, `duration` sets the length of the new segment only.
- A `Blob` or `File` without a MIME type is sent as `video/mp4`. Inline videos are base64-encoded in the request body, so upload large videos (up to 50 MB) with `client.files.upload()` and pass `{ file_id }`.
- List video models with `client.models.video.list()`, or inspect one with `client.models.video.get()`.
- Guide: https://docs.grok.com/developers/model-capabilities/video/generation
- Source: https://docs.grok.com/developers/sdk/typescript/images-and-video (retrieved 2026-12-07)

## Related

- [Files](./files.md)
- [Models](./models.md)
- [Image generation](./image-generation.md)
