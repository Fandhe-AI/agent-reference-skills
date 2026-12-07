---
source: https://docs.grok.com/developers/sdk/typescript/responses
---

# Working with responses

Every completed `ModelResponse` exposes helpers and typed output items.

## Signature / Usage

```typescript
import { isFunctionCall, isMessage, isReasoning } from '@grok/sdk';

for (const item of response.output) {
  if (isMessage(item)) {
    console.log('message', item.content);
  } else if (isFunctionCall(item)) {
    console.log('function', item.name, item.arguments);
  } else if (isReasoning(item)) {
    console.log('reasoning item', item.id);
  }
}
```

```typescript
const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'Write a haiku about the ocean.',
});

console.log(response.watermarked);
```

## Options / Props

| Member | Description |
| --- | --- |
| `response.toText()` | Concatenates all output text parts. |
| `response.toInput()` | Returns output items formatted for a subsequent turn. |
| `response.toJson(schema?)` | Parses completed JSON output and optionally validates it with a Standard Schema validator. |
| `response.parsed` | Non-throwing JSON parse (`null` if incomplete or invalid). |
| `response.output` | Typed array of output items. |
| `response.usage` | Token counts, server-side tool use, and `cost_usd` when available. |
| `response.http` | HTTP status, headers, SpaceXSI request ID (`requestId`), and client request ID (`clientRequestId`). |
| `response.watermarked` | `true` when the API watermarked the text output. |
| `response.raw` | Raw response object from the API, including fields added after your SDK version. |

## Notes

- Watermarking: when output watermarking is enabled for a model, the API includes the `x-watermark: true` response header; `response.watermarked` is `true` when present, `false` otherwise. With `stream: true`, `stream.watermarked` is available as soon as `create()` resolves, alongside `stream.http`. See https://docs.grok.com/developers/advanced-api-usage/watermarking.
- Source: https://docs.grok.com/developers/sdk/typescript/responses (retrieved 2026-12-07)

## Related

- [Structured outputs](./structured-outputs.md)
- [Streaming](./streaming.md)
