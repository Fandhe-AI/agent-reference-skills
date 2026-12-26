# plugin-ts: Customization

## Signature / Usage

Prefix TypeScript names, change how a schema type prints, and remove descriptions through `pluginTs()` in your [TypeScript plugin configuration](../plugins/plugin-ts.md#example).

### Prefix type names

Call `resolverTs.name` inside `resolver.name` to keep the PascalCase rule.

```typescript [kubb.config.ts]
import { pluginTs, resolverTs } from '@kubb/plugin-ts'

pluginTs({
  resolver: {
    name(name) {
      return 'Api' + resolverTs.name(name)
    },
  },
})
```

`Pet` becomes `ApiPet`. File names change only with a `resolver.file` override. See every [resolver member](../plugins/plugin-ts.md#resolver-members).

### Map schema types

Each [printer handler](../plugins/plugin-ts.md#printer) returns the TypeScript type as a string.

```typescript [kubb.config.ts]
pluginTs({
  printer: {
    nodes: {
      date: () => 'Date',
      integer: () => 'bigint',
    },
  },
})
```

`birthday?: string` becomes `birthday?: Date`, and `age?: number` becomes `age?: bigint`. Each schema has its own handler:

| Schema                                  | Handler                               |
| --------------------------------------- | ------------------------------------- |
| `format: date`                          | `date`                                |
| `format: date-time`                     | `datetime`                            |
| `integer`, `format: int32` or no format | `integer`                             |
| `integer`, `format: int64`              | `bigint`, already `bigint` by default |

> [!WARNING]
> A handler that returns a TypeScript compiler node is deprecated and is removed in the next major. Until then, it needs `@kubb/parser-ts` and `typescript` 5 or 6, or `@typescript/typescript6` next to TypeScript 7. Without `@kubb/parser-ts`, the build stops and tells you to install it.

### Remove descriptions

Clear schema descriptions with a [macro](../reference/plugin-options.md#macros).

```typescript [kubb.config.ts]
import { defineMacro } from 'kubb/kit'

const dropDescriptions = defineMacro({
  name: 'drop-descriptions',
  schema(node) {
    return 'description' in node && node.description
      ? { ...node, description: undefined }
      : undefined
  },
})

pluginTs({ macros: [dropDescriptions] })
```

The `@description` JSDoc disappears, and the OpenAPI document stays unchanged. The macro also works with `pluginZod`, with [one exception](./zod-customization.md#remove-descriptions).

## Notes

- Migration (5.11 → 5.20): `ast.defineMacro` from `kubb/kit` is now imported as `defineMacro`; printer handlers return type strings instead of `ts.factory` nodes
- Migration (v5 → v6): `operations` now defaults to `'inline'`, so `@kubb/plugin-ts` writes only schema types; see [ts-migrate-to-v6](./ts-migrate-to-v6.md) (6.0.0 CHANGELOG)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/guides/customization (`packages/plugin-ts/docs/guides/customization.md` of `@kubb/plugin-ts@6.0.15`, retrieved 2026-12-26)

## Related

- [plugin-ts](../plugins/plugin-ts.md)
- [ts-migrate-to-v6](./ts-migrate-to-v6.md)
- [zod-customization](./zod-customization.md)
