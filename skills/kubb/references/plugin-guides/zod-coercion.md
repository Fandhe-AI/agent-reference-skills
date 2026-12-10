# plugin-zod: Coercion

Set `coercion` to convert form data and query strings with `z.coerce` before Zod validates them. Also shows which keys turn off which format checks.

## Signature / Usage

### Turn on coercion

Pass `true` to coerce strings, numbers, and dates, or an object to pick the primitives. See Zod's [Coercion for primitives](https://zod.dev/?id=coercion-for-primitives).

```typescript
import { pluginZod } from '@kubb/plugin-zod'

pluginZod({ coercion: { numbers: true } })
```

Before:

```typescript
limit: z.int().optional(),
```

After:

```typescript
limit: z.coerce.number().int().optional(),
```

| Value                            | Effect                                                                                                                                                                                   |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `false` (default)                | No coercion, except `format: int64` fields, which use `z.coerce.bigint().pipe(z.int64())` because JSON holds a number. With the adapter's `integerType: 'number'`, they print `z.int()`. |
| `true`                           | Coerces strings, numbers, and dates with `z.coerce.string()`, `z.coerce.number()`, and `z.coerce.date()`.                                                                                |
| `{ dates?, strings?, numbers? }` | Coerces only the primitives you pick.                                                                                                                                                    |

### Coerce strings

`strings` prints string fields as `z.coerce.string()`.

- It replaces the `base64`, `base64url`, `jwt`, `ulid`, `iban`, `duration`, and `hostname` validators, so Zod stops checking those formats.
- `email`, `uri`, `uuid`, `ipv4`, and `ipv6` keep their validator and are not coerced.

### Coerce numbers

`numbers` coerces number and integer fields, and enums with a numeric `format` such as `int32`.

- Integers typed as `number` print as `z.coerce.number().int()`, or `z.coerce.number().check(z.int())` with Zod Mini. `format: int32` and `uint32` add `.min()` and `.max()` for the format's range.
- `format: int64` fields typed as `bigint`, the adapter default, keep `z.coerce.bigint().pipe(z.int64())`, which converts, then checks the 64-bit range.
- A `oneOf` whose discriminator is a coerced enum prints as `z.union`, because `z.discriminatedUnion` cannot read coerced values.
- Other enums are not coerced.

### Coerce dates

`dates` coerces only fields typed as `Date`, which needs `dateType: 'date'` on the adapter.

- Fields kept as ISO strings are never coerced.
- `format: time` fields are never coerced, because `new Date()` cannot parse a bare `HH:mm:ss`. For a time-of-day type such as `Temporal.PlainTime`, see [Encode custom types](https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/customization#encode-custom-types).

## Notes

- Original NOTE: With `compile`, coerced fields run on Zod's interpreter. See [Compile Zod schemas](https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/compiled-schemas#coerced-and-int64-fields).
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/coercion (`@kubb/plugin-zod@5.14.0`, kubb-labs/plugins tag `@kubb/plugin-zod@5.14.0`, retrieved 2026-12-10)

## Related

- [zod-format-mappings](./zod-format-mappings.md)
- [zod-compiled-schemas](./zod-compiled-schemas.md)
- [zod-customization](./zod-customization.md)
- [plugin-zod](../plugins/plugin-zod.md)
