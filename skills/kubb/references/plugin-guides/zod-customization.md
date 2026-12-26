# plugin-zod: Customization

## Signature / Usage

Prefix inferred types, change Zod validators, and encode custom request types through `pluginZod()` in your [Zod plugin configuration](../plugins/plugin-zod.md#example).

### Prefix inferred types

Turn on `inferred` and override `resolver.schema.typeName`, which receives the schema name, such as `Pet`:

```typescript [kubb.config.ts]
pluginZod({
  inferred: true,
  resolver: { schema: { typeName: (name) => 'Api' + name } },
})
```

`PetSchemaType` becomes `ApiPet`, and the schema constant stays `petSchema`.

### Use numbers for int64 fields

Replace the `bigint` printer handler:

```typescript [kubb.config.ts]
pluginZod({ printer: { nodes: { bigint: () => 'z.int()' } } })
```

`id: z.coerce.bigint().pipe(z.int64())` becomes `id: z.int()`. To change `int64` fields for every plugin, set the adapter's [`integerType`](../adapters/adapter-oas.md#integertype) instead.

### Remove descriptions

A schema's `title`, `description`, `deprecated` and `examples` print as JSDoc by default, which adds nothing at runtime. Set the [`meta`](../plugins/plugin-zod.md#meta) option to also add them as Zod metadata, or to drop them:

```typescript [kubb.config.ts]
pluginZod({
  meta: ['jsdoc', 'schema'], // JSDoc and Zod metadata
  // only the description at runtime: meta: { description: ['jsdoc', 'schema'] }
  // no metadata: meta: false
})
```

A `$ref` adds only the metadata set beside it at runtime, such as `owner: ownerSchema.describe('The pet owner')`. The referenced schema keeps its own metadata.

### Encode custom types

A printer handler that reads `this.options.direction` decodes responses and encodes requests. This example maps ISO times to `Temporal.PlainTime`.

#### Write a direction-aware handler

Return one expression for `'encode'` (request bodies and parameters) and another for `'decode'` (responses). Set `inferred: 'codec'` so the client types follow the conversion, and set the client `validator` so the client runs it. Without request validation, the client sends the `Temporal.PlainTime` unencoded.

```typescript [kubb.config.ts]
import { pluginZod, type PrinterZodNodes } from '@kubb/plugin-zod'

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

The formats `time`, `date`, and `date-time` use the `time`, `date`, and `datetime` handlers. Type the handlers as `PrinterZodNodes` so `this.options` gets the standard Zod printer options, because the inline `printer.nodes` type also covers the Zod Mini handlers.

#### Provide Temporal

Use a runtime that provides `Temporal`, or add its polyfill through a generated import or banner.

> [!IMPORTANT]
> With `inferred: true` instead of `'codec'`, a request type is the encoded string, not `Temporal.PlainTime`. Types from `pluginTs` describe the wire format.

For `Date` fields, set `dateType: 'date'` on the adapter instead.

### Import a custom codec

Override a printer handler and register its import with `this.import`. This example uses `myCodec.uint64()` from your package for `int64` fields:

```typescript [kubb.config.ts]
import { ast } from 'kubb/kit'

pluginZod({
  printer: {
    nodes: {
      bigint() {
        this.import(ast.factory.createImport({ names: [{ name: 'myCodec' }], path: 'my-codec/zod' }))
        return 'myCodec.uint64()'
      },
    },
  },
})
```

```typescript [src/gen/zod/petSchema.ts]
import { myCodec } from 'my-codec/zod'

export const petSchema = z.object({ id: myCodec.uint64() })
```

Leave `root` unset on `createImport` to keep the package specifier. With `root` set, Kubb rewrites it as a relative file path. See the [printer guide](../guides/printers.md).

## Notes

- Migration (5.11 → 5.20): `integer` / `format: int64` printed `z.coerce.bigint()` (was `z.bigint()`); the Encode custom types example uses `inferred: 'codec'` (was `inferred: true`)
- Migration (5.9 → 5.14): the new `meta` option chooses where a schema's `title`, `description`, `deprecated` and `examples` print (`'jsdoc'` by default, `'schema'` for Zod metadata, both, or `false`). The default prints them once as JSDoc, so generated schemas no longer carry a description at runtime: `schema.description`, `z.toJSONSchema()` and the tool input schemas of `@kubb/plugin-mcp` no longer see it. Set `meta: { description: ['jsdoc', 'schema'] }` or `meta: ['jsdoc', 'schema']` to keep them (5.14.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-zod/guides/customization (`packages/plugin-zod/docs/guides/customization.md` of `@kubb/plugin-zod@5.14.4`, retrieved 2026-12-26)

## Related

- [plugin-zod](../plugins/plugin-zod.md)
- [zod-format-mappings](./zod-format-mappings.md)
- [zod-inferred-types](./zod-inferred-types.md)
- [ts-customization](./ts-customization.md)
