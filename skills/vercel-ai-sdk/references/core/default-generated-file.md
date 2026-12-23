---
source: https://ai-sdk.dev/docs/reference/ai-sdk-core/default-generated-file
---

# DefaultGeneratedFile

A concrete implementation of the `GeneratedFile` interface that provides lazy conversion between base64, Uint8Array, and UTF-8 text formats.

## Signature / Usage

```ts
import { DefaultGeneratedFile } from 'ai';

const file = new DefaultGeneratedFile({
  data: uint8ArrayData,
  mediaType: 'image/svg+xml',
});

console.log(file.base64); // Automatically converted to base64
console.log(file.uint8Array); // Original Uint8Array
console.log(file.text); // Lazily decoded as UTF-8 text
```

## Options / Props

Constructor parameters:

| Name | Type | Description |
| --- | --- | --- |
| data | `string \| Uint8Array` | The file data as either a base64 encoded string or Uint8Array. |
| mediaType | `string` | The IANA media type of the file. |

Properties:

| Name | Type | Description |
| --- | --- | --- |
| base64 | `string` | File as a base64 encoded string. Lazily converted from Uint8Array if needed. |
| uint8Array | `Uint8Array` | File as a Uint8Array. Lazily converted from base64 if needed. |
| text | `string` | File decoded as a UTF-8 string. Lazily decoded from Uint8Array if needed. Useful for text-based files such as SVGs. |
| mediaType | `string` | The IANA media type of the file. |

## Notes

- Source: https://ai-sdk.dev/docs/reference/ai-sdk-core/default-generated-file (ai@7.1.19, retrieved 2026-12-24)

## Related

- [generateText](./generate-text.md)
