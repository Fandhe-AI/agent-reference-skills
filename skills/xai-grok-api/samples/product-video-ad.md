---
source: https://docs.grok.com/cookbook/examples/product-video-ad
---

# Product Photo to Video Ad

Cookbook pipeline that turns a product photo into a vertical video ad: a creative brief, three edited scenes, Grok's pick of the best, then video and voiceover.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported; ffmpeg optional for mixing the voiceover):

```bash
cd examples/product-video-ad/typescript
npm install
npm run web
```

Make an ad from the terminal by passing a photo and a description:

```bash
npm start -- ./your-product.jpg "What the product is and who it's for"
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/product-video-ad/typescript` assumes you start there.
- `writeBrief()` sends the photo to `grok-4.7` for a brief as structured output; `placeProduct()` edits the photo per scene with `client.images.edit()` in a 9:16 frame; `pickBest()` compares the original and the three scenes in one request.
- `animate()` starts an eight-second video with `client.videos.generate()` and waits with `client.videos.wait()`; the API cannot cancel a started video, so it keeps rendering after the page closes.
- A run makes three images and one video and cost about $1.35.
- Source: https://docs.grok.com/cookbook/examples/product-video-ad (retrieved 2026-12-07)

## Related

- [Video generation](../references/media/video-generation.md)
- [Image editing](../references/media/image-editing.md)
- [Image understanding](../references/media/image-understanding.md)
