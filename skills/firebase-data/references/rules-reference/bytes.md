---
source: https://firebase.google.com/docs/reference/rules/rules.Bytes
---

# Bytes

Sequence of bytes, written with a `b` prefix. Used to compare hashes and encoded values.

## Signature / Usage

```
// These are all equal to decimal 42.
b'*'
b'\x2A'
b'\052'

// These are all equivalent
b'€' // 3-byte UTF-8 encoded string
b'\342\202\254'
b'\xE2\x82\xAC'
```

```
b'\xFF\xFF'.size() == 2
b'a'.size() == 1
b'€'.size() == 3 // 3-byte UTF-8 encoded string
```

```
b'\x2A'.toHexString() == '2A'
b'**'.toHexString() == '2A2A'
b'€'.toHexString() == 'E282AC'
```

Adapted (not in the official docs): the result has four characters. See Notes.

```
b'\xFB\xEF\xBE'.toBase64() == '----'
```

## Options / Props

| Member | Returns | Description |
| --- | --- | --- |
| `b'...'` | Bytes | Characters (UTF-8), `\xNN` hexadecimal, or `\NNN` octal |
| `size()` | Integer | Number of bytes |
| `toBase64()` | String | base64url encoding |
| `toHexString()` | String | Hexadecimal encoding, upper case in the examples |

## Notes

- Write two digits for hexadecimal (`b'\x0F'`, not `b'\xF'`) and three for octal (`b'\000'`, not `b'\0'`).
- Corrected: the official page gives `'---'` for the base64url value of `FB EF BE`. Three bytes make four characters, and each group of six bits is 62, which is `-` in base64url.
- Source: https://firebase.google.com/docs/reference/rules/rules.Bytes (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [hashing](./hashing.md)
- [String](./string.md)
