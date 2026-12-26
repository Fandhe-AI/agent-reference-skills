# plugin-zod: Compiled schemas

## Signature / Usage

Set `compile` to wrap generated schemas in `z.compile(...)` for faster validation, and see which schemas stay on the interpreter. Needs Zod 4.5 or later.

### Turn on compile

With `true`, a part that cannot be compiled falls back to the interpreter. With `{ strict: true }`, Zod throws for it instead, except in the [schemas that stay uncompiled](#schemas-that-stay-uncompiled), which Kubb does not wrap.

```typescript [kubb.config.ts]
import { pluginZod } from '@kubb/plugin-zod'

pluginZod({ compile: true })
```

```typescript [src/gen/zod/petSchema.ts]
export const petSchema = z.compile(
  z.object({
    id: z.int(),
    name: z.string(),
  }),
)
```

### Schemas that stay uncompiled

Kubb leaves these schemas without `z.compile(...)`:

- Schemas with circular references (`z.lazy`).
- Bare `$ref` response aliases. An alias that adds its own runtime metadata with `meta: 'schema'`, such as `petSchema.describe('A pet')`, is compiled.
- With `strict: true`, a `z.coerce` or `z.xor` schema, a union with such a member, and a schema that reaches a circular one through a `$ref`, so the module loads without a `ZodCompileUnsupportedError`.

### Coerced and int64 fields

`format: int64` schemas typed as `bigint`, the adapter default, are always coerced. Other schemas are coerced only when [`coercion`](./zod-coercion.md) covers them.

- An object or array with a coerced field is still compiled. Zod runs that field on its interpreter.
- To compile an `int64` schema, set [`integerType: 'number'`](../adapters/adapter-oas.md#integertype) on the adapter.

For every option value, see [`compile`](../plugins/plugin-zod.md#compile).

## Notes

- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/compiled-schemas (`packages/plugin-zod/docs/guides/compiled-schemas.md` of `@kubb/plugin-zod@5.14.4`, retrieved 2026-12-26)

## Related

- [zod-coercion](./zod-coercion.md)
- [zod-format-mappings](./zod-format-mappings.md)
- [plugin-zod](../plugins/plugin-zod.md)
