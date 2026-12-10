# plugin-zod: Format mappings

List of the Zod v4 calls Kubb writes for each OpenAPI type / format (e.g. `format: uuid` → `z.uuid()`) and the keywords that add `z.refine` checks. The Zod Mini column is the output of [`mini: true`](https://kubb.dev/extensions/kubb-labs/plugin-zod/options#mini).

## Signature / Usage

### Integers

| OpenAPI type and format                                  | Zod                                 | Zod Mini                                    | Notes                                                                                                              |
| :------------------------------------------------------- | :---------------------------------- | :------------------------------------------ | :----------------------------------------------------------------------------------------------------------------- |
| `integer`                                                | `z.int()`                           | `z.int()`                                   | Coerced with [`coercion.numbers`](https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/coercion#coerce-numbers) |
| `integer`, `format: int32`                               | `z.int32()`                         | `z.int32()`                                 |                                                                                                                    |
| `integer`, `format: uint32`                              | `z.uint32()`                        | `z.uint32()`                                |                                                                                                                    |
| `integer`, `format: int8` / `int16` / `uint8` / `uint16` | `z.int().min(…).max(…)`             | `z.int().check(z.minimum(…), z.maximum(…))` | Zod has no schema for these, so the range prints as bounds                                                         |
| `integer`, `format: int64` / `uint64`                    | `z.coerce.bigint().pipe(z.int64())` | `z.pipe(z.coerce.bigint(), z.int64())`      | Converts first, because JSON holds a number, then `z.int64()` or `z.uint64()` checks the range.                    |
| `string`, `format: int32` / `int64`                      | `z.string().regex(/^-?\d+$/)`       | `z.string().check(z.regex(/^-?\d+$/))`      | An integer sent as a JSON string. `uint64` uses `/^\d+$/`. A `pattern` in the spec wins.                           |

With [`integerType: 'number'`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) on the adapter, `format: int64` prints `z.int()`.

### Strings

| OpenAPI type and format                                | Zod                            | Zod Mini                          | Notes                                                                                  |
| :----------------------------------------------------- | :----------------------------- | :-------------------------------- | :------------------------------------------------------------------------------------- |
| `string`, `format: uuid`                               | `z.uuid()` or `z.guid()`       | `z.uuid()` or `z.guid()`          | Set by [`guidType`](https://kubb.dev/extensions/kubb-labs/plugin-zod/options#guidtype) |
| `string`, `format: email`                              | `z.email()`                    | `z.email()`                       |                                                                                        |
| `string`, `format: uri` / `url`                        | `z.url()`                      | `z.url()`                         |                                                                                        |
| `string`, `format: hostname`                           | `z.hostname()`                 | `z.hostname()`                    |                                                                                        |
| `string`, `format: ipv4` / `ipv6`                      | `z.ipv4()` / `z.ipv6()`        | `z.ipv4()` / `z.ipv6()`           |                                                                                        |
| `string`, `format: byte` / `base64`                    | `z.base64()`                   | `z.base64()`                      |                                                                                        |
| `string`, `format: base64url`                          | `z.base64url()`                | `z.base64url()`                   |                                                                                        |
| `string`, `contentEncoding: base64` / `base64url`      | `z.base64()` / `z.base64url()` | `z.base64()` / `z.base64url()`    | Other encodings stay `z.string()`                                                      |
| `string`, `format: binary`                             | `z.instanceof(Blob)`           | `z.instanceof(Blob)`              |                                                                                        |
| `string`, `format: jwt`                                | `z.jwt()`                      | `z.jwt()`                         |                                                                                        |
| `string`, `format: ulid`                               | `z.ulid()`                     | `z.ulid()`                        |                                                                                        |
| `string`, `format: iban`                               | `z.iban()`                     | `z.iban()`                        |                                                                                        |
| `string`, `format: duration`                           | `z.iso.duration()`             | `z.iso.duration()`                |                                                                                        |
| `string`, JSON `contentMediaType` with `contentSchema` | `z.string().refine(...)`       | `z.string().check(z.refine(...))` | Must parse as JSON that passes the content schema, and stays a string.                 |

[`coercion.strings`](https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/coercion#coerce-strings) replaces some of these validators with `z.coerce.string()`.

### Dates and times

With the adapter's default `dateType: 'string'`:

| OpenAPI type and format       | Zod                | Zod Mini           |
| :---------------------------- | :----------------- | :----------------- |
| `string`, `format: date`      | `z.iso.date()`     | `z.iso.date()`     |
| `string`, `format: date-time` | `z.iso.datetime()` | `z.iso.datetime()` |
| `string`, `format: time`      | `z.iso.time()`     | `z.iso.time()`     |

### Objects

| OpenAPI type and format                    | Zod                            | Zod Mini                       | Notes                               |
| :----------------------------------------- | :----------------------------- | :----------------------------- | :---------------------------------- |
| `object`, `additionalProperties: <schema>` | `z.record(z.string(), schema)` | `z.record(z.string(), schema)` | Dictionary without fixed properties |
| `object`, `additionalProperties: true`     | `z.looseObject(shape)`         | `z.looseObject(shape)`         | Allows extra keys                   |
| `object`, `additionalProperties: false`    | `z.strictObject(shape)`        | `z.strictObject(shape)`        | Rejects extra keys                  |

### JSON Schema keywords

These keywords print a `z.refine` check in both APIs:

| Keyword                                                      | Check                                                                            |
| ------------------------------------------------------------ | -------------------------------------------------------------------------------- |
| `if`/`then`/`else`, `dependentRequired`, `dependentSchemas`  | Checks the input before parsing, in `z.pipe(z.unknown().check(...), schema)`.    |
| `minProperties`, `maxProperties`                             | Counts the keys of the input before parsing, in the same `z.pipe(...)`.          |
| `propertyNames` on an object that also declares `properties` | Checks every key of the input. A dictionary keeps `z.record(keySchema, schema)`. |
| `contains` with `minContains` and `maxContains`              | Counts the matching items of an array.                                           |
| `uniqueItems`                                                | Rejects an array with duplicate entries.                                         |

To change the call for one type, replace its printer handler. See [Customize generated schemas](https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/customization).

Snippet taken from https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/customization (Use numbers for int64 fields). It replaces the `bigint` printer handler:

```typescript
pluginZod({
  printer: {
    nodes: {
      bigint() {
        return 'z.int()'
      },
    },
  },
})
```

## Notes

- Docs change (5.9.1 → 5.14.0): `format: int64` / `uint64` is listed as `z.coerce.bigint().pipe(z.int64())` (the 5.9.1-era customization page listed `z.coerce.bigint()`); `format: byte` maps to `z.base64()` and only `binary` maps to `z.instanceof(Blob)`; `format: date-time` Zod Mini is `z.iso.datetime()` (the earlier page listed `z.string()`); `additionalProperties: false` is listed as `z.strictObject(shape)`; `int8` / `int16` / `uint8` / `uint16` are listed with `.min()` / `.max()` bounds; `minProperties` / `maxProperties` and `uniqueItems` are listed as `z.refine` checks; the `byte` change is in the 5.13.9 CHANGELOG, the other rows are read from the 5.14.0 docs without a CHANGELOG entry
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/format-mappings (`@kubb/plugin-zod@5.14.0`, kubb-labs/plugins tag `@kubb/plugin-zod@5.14.0`, retrieved 2026-12-10)

## Related

- [zod-customization](./zod-customization.md)
- [zod-coercion](./zod-coercion.md)
- [plugin-zod](../plugins/plugin-zod.md)
