# Resolver customization

## Signature / Usage

A resolver names every symbol and file a plugin writes. Pass only the methods you replace to the plugin's `resolver` option. The rest keep their defaults.

| Method                              | Builds                                         | Plugin                                                                              |
| ----------------------------------- | ---------------------------------------------- | ----------------------------------------------------------------------------------- |
| `name(name)`                        | Every identifier                               | All                                                                                 |
| `file.baseName({ name, extname })`  | A file name, extension included                | All                                                                                 |
| `file.path({ baseName, output })`   | The full file path                             | All                                                                                 |
| `query.keyName(node)`               | A query key, such as `getPetByIdQueryKey`      | `@kubb/plugin-react-query`, `@kubb/plugin-vue-query`, `@kubb/plugin-swr`            |
| `response.status(node, statusCode)` | A response name, such as `GetPetByIdStatus200` | `@kubb/plugin-ts`, `@kubb/plugin-zod`, `@kubb/plugin-valibot`, `@kubb/plugin-faker` |

Each plugin's options page lists its own namespaces. [Resolver overrides](../kit/resolvers.md#resolver-overrides) has the signatures, and [`resolver`](../reference/plugin-options.md#resolver) the shared members.

```typescript [Prefix names]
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

```typescript [Rename and move files]
pluginFaker({
  resolver: {
    file: {
      // fixtures/Pet.mock.ts instead of mocks/createPet.ts
      baseName: ({ name, extname }) => `${name}.mock${extname}`,
      path: ({ baseName }) => `fixtures/${baseName}`,
    },
  },
})
```

```typescript [Query keys]
pluginReactQuery({
  resolver: {
    query: {
      // this.name() keeps the active naming rule: getPetByIdKey
      keyName(node) {
        return `${this.name(node.operationId)}Key`
      },
    },
  },
})
```

> [!WARNING]
> `file.path` replaces the plugin's `output.path` and `group` layout. The returned path resolves against the root `output.path` and must stay inside it. A file moved out of the plugin's `output.path` is left out of that plugin's `index.ts` barrel.

## Notes

- Migration (5.11 → 5.20): the 5.11 docs said a returned `file.path` may not escape the project root and showed `path({ baseName, output })` returning `${output.path}/mocks/${baseName}`; the 5.20 docs resolve it against the root `output.path` directory, which it must stay inside (docs diff 5.11 → 5.20; the `KUBB_PATH_TRAVERSAL` catalog entry changed the same way)
- Migration (5.20 → 5.40): the resolver override shape lists `file.name` (names a node's file before casing; return `undefined` to keep the default) and `imports`; `defineResolver` parts and a list argument to `setResolver` were added (v5.23.1, #4688). `driver.getResolver(pluginName)` is deprecated in favor of `ctx.getResolver(pluginName)` / `getResolver(pluginName)` (`reference/deprecations.md`).
- Source: https://kubb.dev/docs/5.x/how-to/customize#resolvers (`docs/5.x/how-to/customize.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [customize](./customize.md)
- [resolvers](./resolvers.md)
- [creating-plugins](./creating-plugins.md)
- [concepts-plugins](./concepts-plugins.md)
