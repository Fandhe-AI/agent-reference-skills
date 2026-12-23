---
source: https://firebase.google.com/docs/reference/rules/rules.hashing
---

# hashing

Hash functions with the `hashing.` prefix.

## Signature / Usage

```
sha256(bytes_or_string) returns rules.Bytes
```

## Options / Props

| Function | Algorithm |
| --- | --- |
| `hashing.crc32(bytes_or_string)` | CRC32 |
| `hashing.crc32c(bytes_or_string)` | CRC32C |
| `hashing.md5(bytes_or_string)` | MD5 |
| `hashing.sha256(bytes_or_string)` | SHA-256 |

All functions return `Bytes`.

## Notes

- A string argument is encoded as UTF-8.
- To compare the result with a stored text, convert it with `toHexString()` or `toBase64()`.
- CRC32, CRC32C and MD5 are not secure hashes. Use them only as checksums.
- Source: https://firebase.google.com/docs/reference/rules/rules.hashing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Bytes](./bytes.md)
