---
source: https://docs.grok.com/cookbook/examples/photo-to-time-lapse
---

# Photo to Time-Lapse

Cookbook app that plans stages with Grok, edits one photo per stage, and renders a ten-second video that passes through every edit at a pinned moment.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/photo-to-time-lapse/typescript
npm install
npm run web
```

Make a time-lapse from the terminal with a preset or your own words:

```bash
npm start -- ./your-photo.jpg day-to-night
npm start -- ./your-photo.jpg "A field of tulips, from closed buds to full bloom"
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/photo-to-time-lapse/typescript` assumes you start there.
- Presets are `seasons`, `day-to-night`, `sketch-to-painting`, and `construction`.
- Each stage is made with `client.images.edit()` always from the original photo, which keeps the camera and framing identical across stills.
- `client.videos.generate()` starts one `grok-imagine-video-1.5` job: the first still as `image`, middle stills as `keyframes`, and the last as `last_frame`. The API takes at most four keyframes, strictly inside the clip, on a grid of thirds of a second, with no two in the same slot.
- SDK 0.2.2 has `keyframes` but not `last_frame`, so the source adds `last_frame` with a cast and passes its image as a data URL.
- The video URL is temporary, so download it as soon as the job is done. A started video keeps rendering and is billed, because the API cannot cancel one. A run cost $1.72, almost all of it the video.
- Source: https://docs.grok.com/cookbook/examples/photo-to-time-lapse (retrieved 2026-12-07)

## Related

- [Video generation](../references/media/video-generation.md)
- [Image editing](../references/media/image-editing.md)
- [Image to video](../references/media/video-image-to-video.md)
