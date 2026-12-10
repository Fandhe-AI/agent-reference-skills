# plugin-ts: Customization

Customize the generated types: prefix TypeScript names, change how schema types are printed, and remove descriptions.

## Signature / Usage

Start from the [TypeScript plugin example](https://kubb.dev/extensions/kubb-labs/plugin-ts#example) and apply the following to its `pluginTs()`.

### Prefix type names

Override `resolver.name`, calling `resolverTs.name` first to keep the plugin's PascalCase rule:

```typescript
import { pluginTs, resolverTs } from '@kubb/plugin-ts'

pluginTs({
  resolver: {
    name(name) {
      return 'Api' + resolverTs.name(name)
    },
  },
})
```

Before:

```typescript
export type Pet = { name: string }
```

After:

```typescript
export type ApiPet = { name: string }
```

The file name changes only when you also override `resolver.file`. For all [resolver members](https://kubb.dev/extensions/kubb-labs/plugin-ts/options#resolver-members), see the official options page.

### Map schema types

Replace a [printer handler](https://kubb.dev/extensions/kubb-labs/plugin-ts/options#printer). Each handler returns the TypeScript type as a string:

```typescript
import { pluginTs } from '@kubb/plugin-ts'

pluginTs({
  printer: {
    nodes: {
      date() {
        return 'Date'
      },
      integer() {
        return 'bigint'
      },
    },
  },
})
```

Before:

```typescript
export type Pet = {
  birthday?: string
  age?: number
}
```

After:

```typescript
export type Pet = {
  birthday?: Date
  age?: bigint
}
```

Each schema has its own dedicated handler:

| Schema                                  | Handler                               |
| --------------------------------------- | ------------------------------------- |
| `format: date`                          | `date`                                |
| `format: date-time`                     | `datetime`                            |
| `integer`, `format: int32` or no format | `integer`                             |
| `integer`, `format: int64`              | `bigint`, already `bigint` by default |

### Remove descriptions

Remove schema descriptions with a [macro](https://kubb.dev/docs/5.x/reference/plugin-options#macros):

```typescript
import { pluginTs } from '@kubb/plugin-ts'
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

Before:

```typescript
export type Pet = {
  /**
   * @description The name of the pet
   * @type string
   */
  name: string
}
```

After:

```typescript
export type Pet = {
  name: string
}
```

## Notes

- The OpenAPI document is unchanged. The same macro also works with `pluginZod` (with an exception; see Remove descriptions in zod-customization)
- Handlers that return compiler nodes are deprecated and will be removed in the next major version. Until then they need `@kubb/parser-ts` and `typescript` 5 / 6 (`@typescript/typescript6` for TypeScript 7); without `@kubb/parser-ts` the build stops with an error prompting you to install it
- Migration (5.11 → 5.20): `ast.defineMacro` from `kubb/kit` is now imported as `defineMacro`; printer handlers return type strings instead of `ts.factory` nodes
- Migration (v5 → v6): `operations` now defaults to `'inline'`, so `@kubb/plugin-ts` writes only schema types; see [ts-migrate-to-v6](./ts-migrate-to-v6.md) (6.0.0 CHANGELOG)
- Source inconsistency: the Remove descriptions "Before" example keeps `@type string` in the property comment, but the 6.0.0 CHANGELOG says property comments no longer end with `@type`. The example is kept as published
- Source: https://kubb.dev/extensions/kubb-labs/plugin-ts/guides/customization (`@kubb/plugin-ts@6.0.12`, kubb-labs/plugins tag `@kubb/plugin-ts@6.0.12`, retrieved 2026-12-10)

## Related

- [plugin-ts](../plugins/plugin-ts.md)
- [ts-migrate-to-v6](./ts-migrate-to-v6.md)
- [zod-customization](./zod-customization.md)
