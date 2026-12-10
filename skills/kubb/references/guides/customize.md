# 生成コードのカスタマイズ

Plugin をフォークせずに生成内容を変えるオプションが 3 つある。公式の `how-to/customize` ページはこれらを 1 ページにまとめている。詳細は個別ページ（[resolver-customization](./resolver-customization.md)・[macros](./macros.md)・[printers](./printers.md)）を参照。

## Signature / Usage

| You want to change | Use | Applies to |
| --- | --- | --- |
| What a type, function, or file is called, or where a file lands | `resolver` | The plugin you set it on |
| The schema itself, such as a field type, a name, or metadata | `macros` | Every plugin you pass the macro to |
| The code printed for one schema type, such as `date` | `printer.nodes` | `@kubb/plugin-ts`, `@kubb/plugin-zod`, `@kubb/plugin-faker` |

Macros run before the resolver, so when a macro renames a node, the generated names, paths, and files follow. The flow is: AST → Macros → Template; the Template calls the Resolver (names and paths) and the Printer (code per schema type); both feed the files.

```typescript
import { pluginTs, resolverTs } from '@kubb/plugin-ts'

pluginTs({
  resolver: {
    // Calls the preset to keep PascalCase: Pet becomes ApiPet
    name(name) {
      return `Api${resolverTs.name(name)}`
    },
  },
})
```

An override gets its context as `this` and as its second argument. In an arrow function, read the second argument and assert it with `!`, since it is typed as optional: `(node, ctx) => ctx!.base(node)`.

## Notes

- Source: https://kubb.dev/docs/5.x/how-to/customize (kubb@5.40.0 の docs/5.x/how-to/customize.md、取得日 2026-12-10)
- Migration (5.20 → 5.40): this page is new. It replaces the 5.20 pages `how-to/resolvers`, `how-to/macros` and `how-to/printers`, which are kept as [resolver-customization](./resolver-customization.md), [macros](./macros.md) and [printers](./printers.md); the "Resolvers" / "Macros" / "Printers" sections of the official page are the sources of those three reference pages.
- Each plugin's options page lists its own resolver namespaces; the shared members are in the plugin options reference (`resolver`).

## Related

- [resolver-customization](./resolver-customization.md)
- [macros](./macros.md)
- [printers](./printers.md)
- [architecture](./architecture.md)
