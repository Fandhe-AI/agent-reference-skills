# plugin-zod: Coercion

## Signature / Usage

Set `coercion` to convert form data and query strings with `z.coerce` before Zod validates them.

### Turn on coercion

```typescript [kubb.config.ts]
pluginZod({ coercion: { numbers: true } })
```

See Zod's [Coercion for primitives](https://zod.dev/?id=coercion-for-primitives).

| Value                            | Effect                                                                                                                                               |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `false` (default)                | No coercion. `format: int64` fields still use `z.coerce.bigint().pipe(z.int64())`. With the adapter's `integerType: 'number'`, they print `z.int()`. |
| `true`                           | Coerces strings, numbers, and dates with `z.coerce.string()`, `z.coerce.number()`, and `z.coerce.date()`.                                            |
| `{ dates?, strings?, numbers? }` | Coerces only the picked primitives.                                                                                                                  |

### Coerce strings

`strings` prints string fields as `z.coerce.string()`.

- It replaces the `base64`, `base64url`, `jwt`, `ulid`, `iban`, `duration`, and `hostname` format checks.
- `email`, `uri`, `uuid`, `ipv4`, and `ipv6` keep their validator and are not coerced.

### Coerce numbers

`numbers` coerces numbers, integers, and enums with a numeric `format` such as `int32`.

- Integers typed as `number` print `z.coerce.number().int()`, or `z.coerce.number().check(z.int())` with Zod Mini. `format: int32` and `uint32` add `.min()` and `.max()` range checks.
- A `oneOf` whose discriminator is a coerced enum prints `z.union`, since `z.discriminatedUnion` cannot read coerced values.
- Other enums are not coerced.

### Coerce dates

`dates` coerces only fields typed as `Date`, which needs `dateType: 'date'` on the adapter, so ISO string fields stay as they are. `format: time` fields are never coerced, because `new Date()` cannot parse a bare `HH:mm:ss`. For a `Temporal.PlainTime` type, see [Encode custom types](./zod-customization.md#encode-custom-types).

With `compile`, coerced fields run on Zod's interpreter, as [Compile Zod schemas](./zod-compiled-schemas.md#coerced-and-int64-fields) explains.

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/coercion (`packages/plugin-zod/docs/guides/coercion.md` of `@kubb/plugin-zod@5.14.4`, retrieved 2026-12-26)

## Related

- [zod-format-mappings](./zod-format-mappings.md)
- [zod-compiled-schemas](./zod-compiled-schemas.md)
- [zod-customization](./zod-customization.md)
- [plugin-zod](../plugins/plugin-zod.md)
