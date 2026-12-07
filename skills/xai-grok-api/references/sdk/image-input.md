---
source: https://docs.grok.com/developers/sdk/typescript/responses
---

# Image input

Pass a public image URL alongside text using an `input_image` content part, or a `Blob` / `File` for local images.

## Signature / Usage

```typescript
const response = await client.responses.create({
  model: 'grok-4.7',
  input: [
    {
      role: 'user',
      content: [
        { type: 'input_text', text: 'Describe this image.' },
        {
          type: 'input_image',
          image_url: 'https://example.com/image.jpg',
          detail: 'high',
        },
      ],
    },
  ],
});

console.log(response.toText());
```

```typescript
import { readFile } from 'node:fs/promises';

const bytes = new Uint8Array(await readFile('./image.png'));
const image = new Blob([bytes], { type: 'image/png' });

const response = await client.responses.create({
  model: 'grok-4.7',
  input: [
    {
      role: 'user',
      content: [
        { type: 'input_text', text: 'What is in this image?' },
        { type: 'input_image', image },
      ],
    },
  ],
});
```

## Notes

- For a local image, pass a `Blob` or `File` as `image`. The SDK converts it to a data URL and detects JPEG, PNG, or WebP from the leading bytes when the `Blob` has no MIME type.
- Source: https://docs.grok.com/developers/sdk/typescript/responses (retrieved 2026-12-07)

## Related

- [Files](./files.md)
- [Working with responses](./working-with-responses.md)
