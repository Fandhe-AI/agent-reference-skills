---
source: https://firebase.google.com/docs/database/security/regex
---

# Regular expressions in rules

`string.matches(/pattern/)` tests a string in Realtime Database rules. Only a subset of the usual syntax is supported.

## Signature / Usage

New data starts with `foo`:

```text
".validate": "newData.val().matches(/^foo/)"
```

Date in the format YYYY-MM-DD between 1900 and 2099:

```text
".validate": "newData.isString() && newData.val().matches(/^(19|20)[0-9][0-9][-\\/. ](0[1-9]|1[012])[-\\/. ](0[1-9]|[12][0-9]|3[01])$/)"
```

Email address (rejects some valid ones):

```text
".validate": "newData.isString() && newData.val().matches(/^[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,4}$/i)"
```

Basic URL:

```text
".validate": "newData.isString() && newData.val().matches(/^(ht|f)tp(s?):\\/\\/[0-9a-zA-Z]([-.\\w]*[0-9a-zA-Z])*((0-9)*)*(\\/?)([a-zA-Z0-9\\-\\.\\?\\,\\'\\/\\\\+&=%\\$#_]*)?$/)"
```

## Options / Props

| Syntax | Meaning |
| --- | --- |
| `\s` `\w` `\d` `\S` `\W` `\D` | Whitespace, word character, digit, and their negations |
| `\` | Escapes the next character |
| `^` / `$` | Start / end of the string; only as the first / last character of the pattern |
| `*` `+` `?` | Zero or more, one or more, zero or one |
| `.` | Any character |
| `(pattern)` | Group |
| `a\|b` | Either `a` or `b` |
| `[akz]` `[a-z]` `[^0-9]` | Character set, range, negated set |
| `/pattern/i` | Ignore case; the only supported modifier |

## Notes

- Inside a JSON rules file, write each backslash twice, as the examples do.
- Without `^` and `$`, a pattern matches anywhere in the string. Anchor both ends when you validate a complete value.
- The date pattern checks the format only: it accepts `2024-02-31`, and also `/`, `.` or a space as the separator.
- The email pattern allows top-level domains of 2 to 4 letters only, so it rejects longer ones.
- Matching only reports whether the pattern matches. Captures are not available.
- Cloud Firestore and Cloud Storage rules use another syntax: `matches()` takes a string there.
- The URL pattern also accepts `http://`, `ftp://` and hosts without a dot such as `http://localhost`. Do not rely on it before a server requests the URL.
- Source: https://firebase.google.com/docs/storage/security/rules-conditions (string argument, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/security/regex (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rule conditions](./security-rules-conditions.md)
- [Data validation](../rules/data-validation.md)
