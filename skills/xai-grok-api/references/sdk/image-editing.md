---
source: https://docs.grok.com/developers/sdk/typescript/images-and-video
---

# Image editing

Pass a source image with your prompt to `client.images.edit()`.

## Signature / Usage

```typescript
import { openAsBlob } from 'node:fs';

const photo = await openAsBlob('./photo.png');

const result = await client.images.edit({
  model: 'grok-imagine-image-2.0',
  prompt: 'Render this as a pencil sketch with detailed shading',
  image: photo,
});

console.log(result.data[0]?.url);
```

```typescript
const result = await client.images.edit({
  model: 'grok-imagine-image-2.0',
  prompt: 'Place the cat from <IMAGE_0> on the sofa from <IMAGE_1>',
  images: [
    { url: 'https://example.com/cat.png' },
    { file_id: 'file_abc123' },
  ],
  aspect_ratio: '16:9',
});
```

## Notes

- The `image` field accepts a public URL, a base64 data URL, a Files API `file_id`, or a `Blob` or `File` (converted to a data URL automatically).
- When a `Blob` or `File` has no MIME type, such as one returned by `openAsBlob()`, the SDK detects JPEG, PNG, or WebP from its leading bytes. The API rejects image data URLs not typed as one of those formats.
- To combine up to five source images, pass `images` instead of `image` and reference them in the prompt as `<IMAGE_0>`, `<IMAGE_1>`, and so on. The output inherits the first image's aspect ratio unless `aspect_ratio` is set.
- Image edits also accept `output.upload_urls`, as in image generation.
- Guide: https://docs.grok.com/developers/model-capabilities/images/editing
- Source: https://docs.grok.com/developers/sdk/typescript/images-and-video (retrieved 2026-12-07)

## Related

- [Image generation](./image-generation.md)
- [Files](./files.md)
