# Macros

## Signature / Usage

A macro rewrites schema or operation nodes before any template runs.

### Define the macro

Call `defineMacro` from `kubb/kit`. [Macro options and callbacks](../kit/ast.md#macro-options-and-callbacks) lists every callback.

| Field                                      | Does                                                  |
| ------------------------------------------ | ----------------------------------------------------- |
| `name`                                     | Identifies the macro                                  |
| A callback per node kind, such as `schema` | Returns a replacement node, or `undefined` to keep it |
| `match`                                    | Skips nodes the macro does not care about             |
| `enforce: 'pre' \| 'post'`                 | Runs before or after macros without `enforce`         |

Every plugin shares the same AST nodes, so return a new node instead of mutating the input:

```typescript [macroUntagged.ts]
import { defineMacro } from 'kubb/kit'

export const macroUntagged = defineMacro({
  name: 'untagged',
  enforce: 'post',
  operation(node) {
    return node.tags?.length ? undefined : { ...node, tags: ['untagged'] }
  },
})
```

### Register the macro

Pass the macro to the adapter to change what every plugin sees. It runs right after the spec is parsed:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { adapterOas } from '@kubb/adapter-oas'
import { pluginTs } from '@kubb/plugin-ts'
import { macroUntagged } from './macroUntagged'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  adapter: adapterOas({ macros: [macroUntagged] }),
  plugins: [pluginTs()],
})
```

Keep an adapter macro free of state, such as a counter, since a config with `shared` is parsed twice.

Pass it in a plugin's `macros` option to change only that plugin. These macros run after the adapter's and never change the nodes another plugin sees.

In your own plugin, call [`addMacro`](../kit/plugins.md) in `setup` and pass it the user's `macros` option. Within one `enforce` group, macros run in the order added, so the user's macros run after the plugin's.

### Rename a schema

> [!WARNING]
> Renaming only the declaration leaves every `$ref` on the old name, so imports point at a file the plugin no longer writes. Rename the declaration and set `targetName` on every ref in one macro, and register it on the adapter, so every plugin that reads the schema sees the new name.

```typescript [macroRenameSchema.ts]
import { ast, defineMacro } from 'kubb/kit'

export function macroRenameSchema({ from, to }: { from: string; to: string }) {
  return defineMacro({
    // Kubb skips an unchanged build, and only sees new arguments through the name.
    name: `rename-schema-${from}-${to}`,
    schema(node) {
      const refNode = ast.schema.narrow(node, 'ref')
      if (!refNode) return node.name === from ? { ...node, name: to } : undefined

      // A ref node can be the declaration, a pointer to it, or both.
      const renamesDeclaration = refNode.name === from
      const renamesTarget = ast.ref.getName(refNode) === from
      if (!renamesDeclaration && !renamesTarget) return undefined

      return {
        ...refNode,
        ...(renamesDeclaration ? { name: to } : {}),
        ...(renamesTarget ? { targetName: to } : {}),
      }
    },
  })
}
```

Pass it to the adapter:

```typescript
adapter: adapterOas({ macros: [macroRenameSchema({ from: 'Order', to: 'StoreOrder' })] }),
```

### Keep the path casing in operation names

An operation without an `operationId` gets one from its method and lowercased path, so `GET /api/doc/{documentName}` generates `getApiDocDocumentname`. This macro restores the casing of the path, which gives `getApiDocDocumentName`:

```typescript [macroOperationIdCasing.ts]
import { defineMacro } from 'kubb/kit'

export const macroOperationIdCasing = defineMacro({
  name: 'operation-id-casing',
  operation(node) {
    if (!node.method || !node.path) return undefined
    const slug = node.path
      .split(/[^a-zA-Z0-9]+/)
      .filter(Boolean)
      .join('-')
    const operationId = `${node.method.toLowerCase()}_${slug}`

    return node.operationId === operationId.toLowerCase() ? { ...node, operationId } : undefined
  },
})
```

Register it on the adapter, so every plugin uses the same names. Named enums inside an operation keep the lowercased name, because the adapter names them before macros run.

The macro skips a path whose parameters [`pathParamsCasing`](../adapters/adapter-oas.md) renamed. Paths such as `/fooBar` and `/foo-bar` get the same name without a warning. It also rewrites an `operationId` you declared, when that equals the lowercased one.

### Use the built-in macros

`kubb/kit` exports [built-in macros](../kit/ast.md#astmacro) such as `macroDedupeUnion` and `macroDiscriminatorEnum`. Combine them with your own:

```typescript
pluginTs({
  macros: [macroDedupeUnion, macroDiscriminatorEnum({ propertyName: 'kind', values: ['cat', 'dog'] })],
})
```

## Notes

- Migration (5.20 → 5.40): `addMacro(...macros)` takes several macros in one call and `setMacros` is deprecated (v5.23.5, #4742; `reference/deprecations.md`: use `addMacro(...macros)`). The user's `macros` option now goes to `addMacro(...macros)` in a plugin's own `setup`; within one `enforce` group macros run in the order added. `ast.macro.compareOrder` (earlier `compareEnforce`) sorts `enforce` values.
- Migration (5.11 → 5.20): `ast.defineMacro` is deprecated in favor of `defineMacro` from `kubb/kit`, and the macro engine `ast.applyMacros` moved to `ast.macro.apply` (deprecated in 5.18.6; Kubb v6 removes the old names). `ast.composeMacros` was removed in 5.15.2 (changelog v5.18.6 / v5.15.2)
- Migration (5.11 → 5.20): `macroSimplifyUnion` was renamed to `macroDedupeUnion` (5.16.0; the old name stays as a deprecated alias until the next major, `reference/deprecations.md`), and `macroRenameSchema` was removed from `kubb/kit` in 5.15.2, so copy the source shown above into the project (changelog v5.16.0 / v5.15.2). An operation-based `include` runs after macros, so operations a macro retags keep their schemas (v5.29.0, #4833)
- Source: https://kubb.dev/docs/5.x/how-to/customize#macros (`docs/5.x/how-to/customize.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [customize](./customize.md)
- [ast](./ast.md)
- [printers](./printers.md)
- [architecture](./architecture.md)
- [concepts-plugins](./concepts-plugins.md)
