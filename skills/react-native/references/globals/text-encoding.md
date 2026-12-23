---
source: https://reactnative.dev/docs/0.89/global-TextDecoder
---

# TextDecoder / TextEncoder

The global `TextDecoder` and `TextEncoder` classes, as defined in Web specifications. `TextDecoder` decodes bytes into strings.

## Signature / Usage

```tsx
const decoder = new TextDecoder();
decoder.decode(new Uint8Array([104, 195, 169, 121])); // 'héy'
```

Constructor:

```ts
new TextDecoder(label?: string, options?: {fatal?: boolean, ignoreBOM?: boolean});
```

`decode()`:

```ts
decode(
  input?: ArrayBuffer | ArrayBufferView,
  options?: {stream?: boolean},
): string;
```

## Options / Props

| Name | Kind | Description |
| --- | --- | --- |
| `label` | constructor parameter | Defaults to `'utf-8'`. Labels are matched as defined by the Encoding Standard, so aliases such as `'utf8'`, `'latin1'` or `'ascii'` work. |
| `encoding` | instance property | The normalized name of the encoding, for example `'windows-1252'` for the label `'latin1'`. |
| `fatal` | instance property | `true` if invalid input throws a `TypeError`. By default (`false`), invalid bytes are replaced with U+FFFD. |
| `ignoreBOM` | instance property | `true` if a leading byte order mark is kept in the output. By default (`false`), it is removed. |
| `decode()` | instance method | Decodes `input` (an `ArrayBuffer`, typed array or `DataView`). With `{stream: true}`, an incomplete multi-byte sequence at the end is kept and completed by the next `decode()` call. |

## Notes

- Unlike in browsers, only these encodings are supported: `utf-8`; `utf-16le`, `utf-16be`; and the single-byte encodings `ibm866`, `iso-8859-2` to `iso-8859-8`, `iso-8859-8-i`, `iso-8859-10`, `iso-8859-13` to `iso-8859-16`, `koi8-r`, `koi8-u`, `macintosh`, `windows-874`, `windows-1250` to `windows-1258` and `x-mac-cyrillic`. The labels `'latin1'`, `'iso-8859-1'` and `'ascii'` resolve to `windows-1252`.
- Multi-byte legacy encodings such as `shift_jis`, `euc-jp`, `euc-kr`, `gbk`, `gb18030` and `big5`, as well as `x-user-defined`, are not supported. Any label that is not supported throws a `RangeError`.
- `TextEncoder`: the official page only states that it is the global `TextEncoder` class, as defined in Web specifications (https://reactnative.dev/docs/0.89/global-TextEncoder).
- Source: https://reactnative.dev/docs/0.89/global-TextDecoder (react-native-website commit e1b10c3, retrieved 2026-12-23)

## Related

- [Runtime globals](./runtime-globals.md)
- [Network globals](./network-globals.md)
