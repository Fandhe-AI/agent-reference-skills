# plugin-zod: Customization

Customize the generated schemas: prefix inferred types, change the Zod validator, remove metadata, and encode custom request types.

## Signature / Usage

### Prefix inferred types

Turn on `inferred` and override `resolver.schema.typeName`. The callback receives the schema name, such as `Pet`, and returns the type name.

```typescript
import { pluginZod } from '@kubb/plugin-zod'

pluginZod({
  inferred: true,
  resolver: {
    schema: {
      typeName(name) {
        return 'Api' + name
      },
    },
  },
})
```

Before:

```typescript
export type PetSchemaType = z.infer<typeof petSchema>
```

After:

```typescript
export type ApiPet = z.infer<typeof petSchema>
```

The schema constant stays `petSchema`.

### Use numbers for int64 fields

Replace the `bigint` printer handler to validate `int64` fields with `z.int()`.

```typescript
import { pluginZod } from '@kubb/plugin-zod'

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

Before:

```typescript
id: z.coerce.bigint().pipe(z.int64()),
```

After:

```typescript
id: z.int(),
```

To change `int64` fields for every plugin, set the adapter's [`integerType`](https://kubb.dev/extensions/kubb-labs/adapter-oas/options#integertype) instead.

### Remove descriptions

A schema's `title`, `description`, `deprecated` and `examples` print as JSDoc by default, which editors show on hover and which adds nothing at runtime. Set the [`meta`](https://kubb.dev/extensions/kubb-labs/plugin-zod/options#meta) option to also add them as Zod metadata, which `schema.description` and `z.toJSONSchema()` read, or to drop them:

```typescript
pluginZod({
  // JSDoc for editors and Zod metadata at runtime.
  meta: ['jsdoc', 'schema'],
  // Or only the description at runtime: meta: { description: ['jsdoc', 'schema'] }
  // Or drop all metadata: meta: false
})
```

A `$ref` adds only the metadata set beside it at runtime, such as `owner: ownerSchema.describe('The pet owner')`. The referenced schema's own title and description stay on that schema and are not copied to every place that uses it. Its JSDoc still describes the referenced schema, so editors show it on hover.

### Encode custom types

A printer handler that reads `this.options.direction` decodes response values and encodes request values. This example converts ISO time strings to `Temporal.PlainTime`.

#### Write a direction-aware handler

Return one expression for `'encode'` (request bodies and parameters) and another for `'decode'` (responses). Set `inferred: 'codec'` so the client types follow the conversion, and set the client `validator` so the client runs it. Without request validation, the client sends the `Temporal.PlainTime` unencoded.

```typescript
import { pluginZod, type PrinterZodNodes } from '@kubb/plugin-zod'
import { pluginFetch } from '@kubb/plugin-fetch'

const nodes: PrinterZodNodes = {
  time() {
    return this.options.direction === 'encode'
      ? 'z.instanceof(Temporal.PlainTime).transform((value) => value.toString())'
      : 'z.iso.time().transform((value) => Temporal.PlainTime.from(value))'
  },
}

pluginZod({ inferred: 'codec', printer: { nodes } })
pluginFetch({ validator: { request: 'zod', params: 'zod', response: 'zod' } })
```

The formats `time`, `date`, and `date-time` use the `time`, `date`, and `datetime` handlers.

Type the handlers as `PrinterZodNodes`, because the inline `printer.nodes` type also covers Zod Mini, which has no `direction`.

#### Check the generated schemas

Kubb writes a response schema and an input schema, `$ref` targets included:

`src/gen/zod/slotSchema.ts`:

```typescript
export const slotSchema = z.object({
  startsAt: z.iso.time().transform((value) => Temporal.PlainTime.from(value)),
})

export const slotInputSchema = z.object({
  startsAt: z.instanceof(Temporal.PlainTime).transform((value) => value.toString()),
})
```

#### Provide Temporal

Use a runtime that provides `Temporal`, or add its polyfill through a generated import or banner.

For built-in `Date` conversion, set `dateType: 'date'` on the adapter instead.

### Import a custom codec

Override a printer handler and register its import with `this.import`. This example uses `myCodec.uint64()` from your package for `int64` fields:

```typescript
import { ast } from 'kubb/kit'
import { pluginZod } from '@kubb/plugin-zod'

pluginZod({
  printer: {
    nodes: {
      bigint() {
        this.import(ast.factory.createImport({
          name: ['myCodec'],
          path: 'my-codec/zod',
        }))
        return 'myCodec.uint64()'
      },
    },
  },
})
```

`src/gen/zod/petSchema.ts`:

```typescript
// excerpt
import { myCodec } from 'my-codec/zod'

export const petSchema = z.object({
  id: myCodec.uint64(),
})
```

Leave `root` unset on `createImport` to keep the package specifier. With `root` set, Kubb rewrites it as a relative file path.

For the handler context and how overrides compose with macros, see the [printer guide](https://kubb.dev/docs/5.x/how-to/customize#printers).

## Notes

- Migration (5.11 → 5.20): `integer` / `format: int64` printed `z.coerce.bigint()` (was `z.bigint()`); the Encode custom types example uses `inferred: 'codec'` (was `inferred: true`)
- Migration (5.9 → 5.14): the new `meta` option chooses where a schema's `title`, `description`, `deprecated` and `examples` print (`'jsdoc'` by default, `'schema'` for Zod metadata, both, or `false`). The default prints them once as JSDoc, so generated schemas no longer carry a description at runtime: `schema.description`, `z.toJSONSchema()` and the tool input schemas of `@kubb/plugin-mcp` no longer see it. Set `meta: { description: ['jsdoc', 'schema'] }` or `meta: ['jsdoc', 'schema']` to keep them (5.14.0 CHANGELOG)
- Retrieved from the tag, not the live site: on 2026-12-10 the kubb.dev `.md` twin of this page still lacked the `meta` example in Remove descriptions, which the `@kubb/plugin-zod@5.14.0` tag docs and 5.14.0 CHANGELOG have
- Removed upstream (5.14.0): earlier docs also listed OpenAPI 3.1 `propertyNames` → `z.record` / `z.partialRecord`, `patternProperties` → `z.record(z.string().regex(...), valueSchema)`, and `additionalProperties` with fixed properties → `.catchall(valueSchema)`. the 5.14.0 docs mention only `propertyNames` on an object that also declares `properties` (zod-format-mappings); the other details are not re-verified against 5.14.0
- Original IMPORTANT: With `inferred: true` instead of `'codec'`, a request type is the encoded string, not `Temporal.PlainTime`. Types from `pluginTs` describe the wire format.
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/customization (`@kubb/plugin-zod@5.14.0`, kubb-labs/plugins tag `@kubb/plugin-zod@5.14.0`, retrieved 2026-12-10)

## Related

- [plugin-zod](../plugins/plugin-zod.md)
- [zod-format-mappings](./zod-format-mappings.md)
- [zod-inferred-types](./zod-inferred-types.md)
- [ts-customization](./ts-customization.md)
