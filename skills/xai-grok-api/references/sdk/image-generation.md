---
source: https://docs.grok.com/developers/sdk/typescript/images-and-video
---

# Image generation

Generate images from text prompts with `client.images.generate()`.

## Signature / Usage

```typescript
const result = await client.images.generate({
  model: 'grok-imagine-image-2.0',
  prompt: 'A collage of London landmarks in a stenciled street-art style',
});

console.log(result.data[0]?.url);
console.log(result.usage?.cost_usd);
```

```typescript
import { writeFile } from 'node:fs/promises';

const result = await client.images.generate({
  model: 'grok-imagine-image-2.0',
  prompt: 'A futuristic city skyline at night',
  n: 4,
  aspect_ratio: '16:9',
  resolution: '2k',
  response_format: 'b64_json',
});

for (const [index, image] of result.data.entries()) {
  if (image.b64_json) {
    await writeFile(`skyline-${index}.jpg`, Buffer.from(image.b64_json, 'base64'));
  }
}
```

```typescript
const result = await client.images.generate(
  {
    model: 'grok-imagine-image-2.0',
    prompt: 'A futuristic city skyline at night',
    n: 10,
    resolution: '2k',
    response_format: 'b64_json',
  },
  { maxResponseBodyBytes: 128 * 1024 * 1024 },
);
```

```typescript
const result = await client.images.generate({
  model: 'grok-imagine-image-2.0',
  prompt: 'A lighthouse at dawn',
  n: 2,
  output: {
    upload_urls: [
      'https://storage.example.com/lighthouse-1.jpg?signature=...',
      'https://storage.example.com/lighthouse-2.jpg?signature=...',
    ],
  },
});

console.log(result.data.map(image => image.url));
```

## Notes

- Images are returned as temporary URLs by default, so download or persist them promptly.
- Request up to 10 images with `n`, and control output with `aspect_ratio`, `resolution`, and `quality` (supported on `grok-imagine-image-2.0`). `response_format: 'b64_json'` returns base64 data instead of URLs.
- Base64 encoding increases payload size by roughly a third, so large batches of high-resolution images can exceed the default 32 MiB response limit; raise `maxResponseBodyBytes` on those calls.
- Each result provides `data`, `usage`, and `http`. `usage.cost_usd` converts `cost_in_usd_ticks` to US dollars, and `usage` is `null` when omitted by the API.
- `output.upload_urls` takes signed HTTP `PUT` URLs (one per image, using the default `response_format: 'url'`). Each upload sets `Content-Type` to the image's `mime_type` (`image/jpeg` unless the requested quality produces PNG), so sign upload URLs for that type or omit a `Content-Type` constraint. Uploads to Azure Blob SAS URLs also send `x-ms-blob-type: BlockBlob`.
- Guide: https://docs.grok.com/developers/model-capabilities/images/generation
- Source: https://docs.grok.com/developers/sdk/typescript/images-and-video (retrieved 2026-12-07)

## Related

- [Image editing](./image-editing.md)
- [Video generation](./video-generation.md)
