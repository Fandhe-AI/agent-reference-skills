---
source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs#json-schema-support
---

# JSON schema support

The subset of JSON Schema accepted for structured outputs and tool schemas, including rejected schemas and `pattern` regex support.

## Signature / Usage

`text.format` takes a `json_schema` object:

```json
{"type": "json_schema", "name": "...", "schema": {...}}
```

## Options / Props

### Keywords

| | Enforced | Accepted but not enforced |
|---|---|---|
| Any value | `type`, `enum`, `const` | |
| Combining | `anyOf`, `oneOf`, `allOf` | `not`, `if` / `then` / `else` |
| References | `$ref` / `$defs`, including recursive references | `$ref` to an external URL |
| Strings | `minLength`, `maxLength`, `pattern`, `format` ([listed values](#string-formats)) | Other `format` values |
| Numbers | `minimum`, `maximum`, `exclusiveMinimum`, `exclusiveMaximum` | `multipleOf` |
| Objects | `properties`, `required`, `additionalProperties`, `patternProperties`, `propertyNames`, `unevaluatedProperties`, `minProperties`, `maxProperties` | `dependentRequired`, `dependentSchemas` |
| Arrays | `items`, `prefixItems`, `unevaluatedItems`, `minItems`, `maxItems` | `uniqueItems`, `contains`, `minContains`, `maxContains` |

## Notes

- Keywords table: Keywords in the last column are accepted, but the output is not guaranteed to satisfy them.
- Schemas authored against Draft 2020-12 work best; Draft-07 schemas are also accepted.
- `additionalProperties` defaults to `false` for objects that declare `properties`, and a `prefixItems` tuple takes no extra items unless `items` allows them. For a free-form object, use `{"type": "object"}`.
- `oneOf` may accept a value that matches more than one of its alternatives.
- Write each `pattern` to match the entire string, with `^`, `$`, and `.*` for any part left open: `^https://.*$`, not `^https://`.
- Tool schemas follow the same rules (see Function Calling in the tools documentation).
- Source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs (retrieved 2026-12-07)

### String formats

Enforced `format` values: `date` · `time` · `date-time` · `duration` · `email` · `hostname` · `ipv4` · `ipv6` · `uuid` · `uri` · `uri-reference` · `uri-template` · `json-pointer` · `relative-json-pointer`. Formats check syntax only: `2024-02-30` passes as a `date`.

### Rejected schemas (return `400`)

- `enum`, `anyOf`, `oneOf`, or `allOf` with zero entries
- Properties with a schema of `false`
- `items` as an array (use `prefixItems`)
- A recursive `$ref` through `definitions` in `text.format` (use `$defs`)
- A `pattern` that is not a valid regular expression, or that uses backreferences, Unicode property escapes, or word boundaries
- Tool `parameters` whose root is nullable or not an object

### Regex support (`pattern`)

Supported: literals, character classes (`[abc]`, `[a-z]`, `[^abc]`) and `.`; alternation `|`, grouping `(...)`, non-capturing `(?:...)`, named groups `(?<name>...)`; quantifiers `*`, `+`, `?`, `{n}`, `{n,}`, `{n,m}` and lazy forms (`*?`, `+?`, `??`); anchors `^` and `$`; lookahead `(?=...)` and negative lookahead `(?!...)`; case-insensitive `(?i)` or `(?i:...)`; shorthand classes `\d`, `\w`, `\s` and negations; escapes `\n`, `\t`, `\r`, `\f`, `\xHH`, `\uHHHH`, `\u{HHHHHH}`.

Rejected with `400`: backreferences (`\1`, `\k<name>`), Unicode property escapes (`\p{L}`, `\P{Letter}`), word boundaries (`\b`, `\B`).

Accepted but not enforced: lookbehind (`(?<=...)`, `(?<!...)`), inline modifiers other than `i` (`(?m)`, `(?s)`), Python-style named groups (`(?P<name>...)`), and some complex patterns such as `^.+@.{1,30}$`.

## Related

- [Structured outputs](./structured-outputs.md)
- [Structured outputs with tools](./structured-outputs-with-tools.md)
