# Resolvers

## Signature / Usage

A resolver decides identifiers, file names, and paths. Dependent plugins read it, so renamed types still import correctly. See [Resolvers](./resolver-customization.md).

Snippet taken from https://kubb.dev/docs/5.x/reference/kit/resolvers#createresolver:

```typescript [resolver.ts]
import { casing, createResolver, type PluginType, type Resolver } from 'kubb/kit'

type MyResolver = Resolver & { schema: { name(node: { name: string }): string } }

export const resolver = createResolver<PluginType<'plugin-example', object, object, MyResolver>>({
  pluginName: 'plugin-example',
  name: (name) => casing.pascal(name),
  schema: {
    name(node) {
      return this.name(node.name)
    },
  },
})
```

## Notes

- The 5.x docs have no standalone concept page. This page is the section of the architecture page; the details are in [kit/resolvers](../kit/resolvers.md).
- Source: https://kubb.dev/docs/5.x/introduction/architecture#resolvers (`docs/5.x/introduction/architecture.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [kit/resolvers](../kit/resolvers.md)
- [resolver-customization](./resolver-customization.md)
- [concepts-plugins](./concepts-plugins.md)
- [generators](./generators.md)
