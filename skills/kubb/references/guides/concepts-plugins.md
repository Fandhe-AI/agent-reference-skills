# Plugins (concepts)

## Signature / Usage

Each plugin owns one output. [`defineExtension({ kind: 'plugin' })`](../kit/plugins.md) returns the factory you call in `kubb.config.ts`, and its `setup` registers templates, a resolver, and macros.

### Templates

A template turns AST nodes of one kind into files. `render` returns JSX for a [renderer](#renderers), or `FileNode`s. See [Templates](../kit/templates.md).

| `kind`       | `render` runs                                          |
| ------------ | ------------------------------------------------------ |
| `Schema`     | Once per schema node                                   |
| `Operation`  | Once per operation node                                |
| `Operations` | Once per plugin, with every operation its filters keep |

### Resolvers

A resolver decides identifiers, file names, and paths. Dependent plugins read it, so renamed types still import correctly. See [Resolvers](./resolver-customization.md).

### Macros and printers

A macro rewrites AST nodes before templates see them, for every plugin when set on the adapter, or for one plugin. A printer turns a schema node into code for one target, such as a Zod expression. See [Macros](./macros.md) and [Printers](./printers.md).

### Renderers

A renderer turns a template's elements into `FileNode`s. The default `jsxRenderer` from `kubb/jsx` renders JSX without React. Pass another with `addTemplate(template, { renderer })`. See [JSX renderer](../reference/jsx.md#renderers).

### Lifecycle

1. The adapter parses the spec, and Kubb runs the adapter's macros on the result.
2. Each plugin's `setup` and `kubb:plugin:setup` run once, in [plugin order](#dependencies-and-ordering).
3. Kubb walks the AST once, schemas first, passing each node through every plugin's macros and `include`, `exclude`, and `override` filters.
4. Each plugin's `Operations` templates run, then `kubb:plugin:end` fires.
5. After `kubb:plugins:end`, parsers and storage write all files.
6. Format, lint, and `postGenerate` run when configured.

[Lifecycle hooks](../kit/hooks.md) lists every hook.

### Dependencies and ordering

Kubb sorts plugins by `enforce` (`pre`, normal, `post`), then places each after its [dependencies](../kit/extensions.md#dependencies), which win over `enforce`. Ties keep their `plugins` order, and a cycle fails the build. `plugin-ts` runs before `plugin-axios`, which depends on it. `defineConfig` adds `plugin-barrel` with `enforce: 'post'`, so it runs last and sees every emitted file.

Snippet taken from https://kubb.dev/docs/5.x/reference/kit/plugins#plugin-definition:

```typescript [plugin-example.ts]
import { addTemplate, createResolver, defineExtension, defineTemplate, type PluginType, setResolver } from 'kubb/kit'

type PluginExample = PluginType<'plugin-example', { prefix?: string }, { prefix: string }>
const resolver = createResolver({ pluginName: 'plugin-example' })
const template = defineTemplate({ kind: 'Operation', render: () => [] })

export const pluginExample = defineExtension<PluginExample>({
  kind: 'plugin',
  meta: { name: 'plugin-example', version: '1.0.0' },
  setup(options) {
    setResolver(resolver)
    addTemplate(template)
    return { prefix: options.prefix ?? '' }
  },
})
```

## Notes

- The 5.x docs have no standalone concept page. This page is the section of the architecture page; the details are in [kit/plugins](../kit/plugins.md).
- Migration (5.20 → 5.40): Generators are now templates. The 5.40 architecture page says each plugin owns one output, its `setup` runs once to register templates, a resolver, and macros, and a template (`defineTemplate`, `kind: 'Schema' | 'Operation' | 'Operations'`) turns AST nodes of one kind into files. For templates (see [kit/templates](../kit/templates.md)). Kubb orders plugins before setup: sort by `enforce` (`pre`, normal, `post`), then place the first plugin whose dependencies are placed; a dependency cycle fails. Dependencies win over `enforce`, ties keep their order in `plugins`, and `defineConfig` adds `plugin-barrel` with `enforce: 'post'` so it runs last. The lifecycle now reads: adapter parses; each plugin's `setup` and `kubb:plugin:setup` run once; Kubb walks the AST once, schemas first, sending each node to every plugin through its macros and `include` / `exclude` / `override` filters; each plugin's `operations` handler runs, then `kubb:plugin:end` fires; after `kubb:plugins:end` Kubb writes all files through the parsers and storage; format, lint, and `postGenerate` run when the config sets them.
- Source: https://kubb.dev/docs/5.x/introduction/architecture#plugins (`docs/5.x/introduction/architecture.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [kit/plugins](../kit/plugins.md)
- [architecture](./architecture.md)
- [generators](./generators.md)
- [resolvers](./resolvers.md)
- [creating-plugins](./creating-plugins.md)
