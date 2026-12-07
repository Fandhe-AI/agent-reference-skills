---
source: https://docs.grok.com/developers/sdk/typescript/tools
---

# Image generation tool

Use `imageGeneration()` to let the model create or edit images as part of a response.

## Signature / Usage

```typescript
import { writeFile } from 'node:fs/promises';
import { isImageGenerationCall, Grok } from '@grok/sdk';
import { imageGeneration } from '@grok/sdk/tools';

const client = new Grok();

const response = await client.responses.create({
  model: 'grok-4.7',
  input:
    'Generate an image of a corgi surfing a big wave, in the style of a Japanese woodblock print.',
  tools: [imageGeneration()],
});

console.log(response.toText());

const call = response.output.find(isImageGenerationCall);
if (call?.result) {
  await writeFile('corgi.jpg', Buffer.from(call.result, 'base64'));
}
```

## Notes

- Generated images arrive as `image_generation_call` output items with base64 data in `result`.
- Pass `action: 'generate'` or `action: 'edit'` to `imageGeneration()` to restrict which action the model may take.
- When streaming, each call emits `response.image_generation_call.in_progress`, `response.image_generation_call.generating`, and `response.image_generation_call.completed`, followed by a `response.output_item.done` event carrying the completed item.
- For direct control over aspect ratio, resolution, batch count, and output format, use `client.images.generate()` / `client.images.edit()` instead.
- Guide: https://docs.grok.com/developers/tools/image-generation
- Source: https://docs.grok.com/developers/sdk/typescript/tools (retrieved 2026-12-07)

## Related

- [Image generation](./image-generation.md)
- [Image editing](./image-editing.md)
- [Built-in tools](./built-in-tools.md)
