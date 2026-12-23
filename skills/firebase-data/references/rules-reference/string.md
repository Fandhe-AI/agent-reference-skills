---
source: https://firebase.google.com/docs/reference/rules/rules.String
---

# String

Primitive type for text. Strings compare in lexicographic order.

## Signature / Usage

```
// Concatenate a username and an email domain
'username' + '@domain.com'
```

```
// Check if the first character of a string is 'a'
mystring[0] == 'a'

// Check if the string starts with 'abc'
mystring[0:3] == 'abc'
```

```
'user@domain.com'.matches('.*@domain[.]com') == true
'banana'.matches('.*@domain[.]com') == false
```

Adapted (not in the official docs): the last result has one `-` for each character. See Notes.

```
'banana'.replace("a", "o") == 'bonono'
'banana'.replace("ana", "ee") == 'beena'
'foo@test.com'.replace(".", "-") == '------------' // '.' regex match all
```

```
'a/b/c'.split('/') == ['a', 'b', 'c']
```

```
'**'.toUtf8() == b'\x2A\x2A'
'€'.toUtf8() == b'\xE2\x82\xAC'
```

```
string(true) == "true"
string(1) == "1"
string(2.0) == "2.0"
string(null) == "null"
```

## Options / Props

| Member | Returns | Description |
| --- | --- | --- |
| `==`, `!=`, `>`, `<`, `>=`, `<=` | Boolean | Lexicographic comparison |
| `s[i]`, `s[i:j]` | String | Character, or range without the character at `j` |
| `lower()`, `upper()` | String | Changes the case |
| `matches(re)` | Boolean | `true` when the whole string matches |
| `replace(re, sub)` | String | Replaces all matches |
| `size()` | Integer | Number of characters |
| `split(re)` | List | Splits at each match |
| `toUtf8()` | Bytes | UTF-8 encoding |
| `trim()` | String | Removes spaces at both ends |

## Notes

- The `re` arguments use the Google RE2 syntax. `matches()` tests the whole string, so `matches('image/')` is `false` for `image/png`; write `matches('image/.*')`.
- `replace()` and `split()` take a regular expression too. Write `[.]` for a literal dot.
- Corrected: the official page gives a string of 15 hyphens for `'foo@test.com'.replace(".", "-")`. The page says that all matches are replaced and that `.` matches every character, so the result has 12 hyphens.
- Source: https://firebase.google.com/docs/reference/rules/rules.String (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Bytes](./bytes.md)
- [List](./list.md)
- [Data validation](../rules/data-validation.md)
