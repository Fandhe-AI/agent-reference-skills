---
source: https://docs.grok.com/developers/sdk/typescript/files-and-batch
---

# Files

Upload a document, image, or video once with `client.files.upload()` and reference it by ID wherever the API accepts a `file_id`.

## Signature / Usage

```typescript
import { openAsBlob } from 'node:fs';

const file = await client.files.upload({
  file: await openAsBlob('./report.pdf'),
  filename: 'report.pdf',
});

const response = await client.responses.create({
  model: 'grok-4.7',
  input: [
    {
      role: 'user',
      content: [
        { type: 'input_text', text: 'Summarize the key findings in this report.' },
        { type: 'input_file', file_id: file.id },
      ],
    },
  ],
});

console.log(response.toText());
```

```typescript
import { writeFile } from 'node:fs/promises';

for await (const stored of client.files.list()) {
  console.log(stored.id, stored.filename, stored.bytes);
}

const content = await client.files.content(file.id);
await writeFile('report-copy.pdf', await content.bytes());

const { public_url } = await client.files.createPublicUrl(file.id, {
  expires_after: 86_400,
});
console.log(public_url);

await client.files.revokePublicUrl(file.id);
await client.files.delete(file.id);
```

## Notes

- A `File` supplies its own filename; a plain `Blob` (such as one from `openAsBlob()`) requires `filename`. Files persist until deleted, or set `expires_after` between 3,600 and 2,592,000 seconds (1 hour to 30 days).
- `list()` returns the newest files first and auto-paginates during `for await`. `content()` returns a `BinaryResponse`: stream `content.body` or read it with `bytes()`, `text()`, `blob()`, or `arrayBuffer()`.
- Anyone with a public URL can download the file without an API key. Only images, videos, and PDFs up to 50 MiB can have public URLs. Each file has at most one public URL: calling `createPublicUrl()` again returns the existing URL and updates its expiration if you pass a new `expires_after`. Without `expires_after`, the URL lasts until the file is deleted or revoked. After revoking, CDN-cached copies may remain briefly reachable.
- File limits and supported types: https://docs.grok.com/developers/files; public URLs: https://docs.grok.com/developers/files/public-urls
- Source: https://docs.grok.com/developers/sdk/typescript/files-and-batch (retrieved 2026-12-07)

## Related

- [Batch API](./batch-api.md)
- [Image input](./image-input.md)
