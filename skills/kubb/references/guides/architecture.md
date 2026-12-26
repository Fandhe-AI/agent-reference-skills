# Architecture

## Signature / Usage

Kubb runs your spec through one pipeline, and you can replace or extend each stage.

| Stage                | Job                                        | Output                     |
| -------------------- | ------------------------------------------ | -------------------------- |
| [Adapter](#adapters) | Reads the spec and resolves references     | An `InputNode`             |
| [AST](#ast)          | Describes schemas and operations neutrally | Schema and operation nodes |
| [Plugins](#plugins)  | Run templates that pick files to emit      | `FileNode`s                |
| [Parsers](#parsers)  | Print each file's nodes                    | Source code                |
| [Storage](#storage)  | Writes the files                           | Files on disk or in memory |

For `GET /pet/{petId}`, `plugin-ts` emits the `Pet` type and `plugin-axios` a `getPetById` function that imports it, as [Generate your first client](../getting-started/quick-start.md) shows.

### Adapters

An adapter handles format specifics: references, nullability, discriminators, and formats. The default is the [OpenAPI adapter](../adapters/adapter-oas.md), and a [custom adapter](../kit/adapters.md) maps another format to the same AST.

### AST

Plugins share the adapter's AST, so none resolves references itself. An `InputNode` holds the schemas and the operations, whose parameters, bodies, and responses link to schema nodes.

Every node has a `kind`, and schema nodes also have a `type`. See [AST and node builders](../kit/ast.md).

### Plugins

Each plugin owns one output. [`defineExtension({ kind: 'plugin' })`](../kit/plugins.md) returns the factory you call in `kubb.config.ts`, and its `setup` registers templates, a resolver, and macros.

#### Templates

A template turns AST nodes of one kind into files. `render` returns JSX for a [renderer](#renderers), or `FileNode`s. See [Templates](../kit/templates.md).

| `kind`       | `render` runs                                          |
| ------------ | ------------------------------------------------------ |
| `Schema`     | Once per schema node                                   |
| `Operation`  | Once per operation node                                |
| `Operations` | Once per plugin, with every operation its filters keep |

#### Resolvers

A resolver decides identifiers, file names, and paths. Dependent plugins read it, so renamed types still import correctly. See [Resolvers](./resolver-customization.md).

#### Macros and printers

A macro rewrites AST nodes before templates see them, for every plugin when set on the adapter, or for one plugin. A printer turns a schema node into code for one target, such as a Zod expression. See [Macros](./macros.md) and [Printers](./printers.md).

#### Renderers

A renderer turns a template's elements into `FileNode`s. The default `jsxRenderer` from `kubb/jsx` renders JSX without React. Pass another with `addTemplate(template, { renderer })`. See [JSX renderer](../reference/jsx.md#renderers).

#### Lifecycle

1. The adapter parses the spec, and Kubb runs the adapter's macros on the result.
2. Each plugin's `setup` and `kubb:plugin:setup` run once, in [plugin order](#dependencies-and-ordering).
3. Kubb walks the AST once, schemas first, passing each node through every plugin's macros and `include`, `exclude`, and `override` filters.
4. Each plugin's `Operations` templates run, then `kubb:plugin:end` fires.
5. After `kubb:plugins:end`, parsers and storage write all files.
6. Format, lint, and `postGenerate` run when configured.

[Lifecycle hooks](../kit/hooks.md) lists every hook.

#### Dependencies and ordering

Kubb sorts plugins by `enforce` (`pre`, normal, `post`), then places each after its [dependencies](../kit/extensions.md#dependencies), which win over `enforce`. Ties keep their `plugins` order, and a cycle fails the build. `plugin-ts` runs before `plugin-axios`, which depends on it. `defineConfig` adds `plugin-barrel` with `enforce: 'post'`, so it runs last and sees every emitted file.

### Parsers

Each `FileNode` goes to the parser that claims its extension. Without a `parsers` option, `defineConfig` adds `parserTs` (`.ts`, `.js`), `parserTsx` (`.tsx`, `.jsx`), and `parserMd` (`.md`, `.markdown`). The TypeScript parser prints a file's banner, imports, and source nodes. See [Parsers](../kit/parsers.md).

### Storage

Storage decides where files go and skips unchanged files.

| Driver            | Writes to                                                                                           |
| ----------------- | --------------------------------------------------------------------------------------------------- |
| `fsStorage()`     | Disk. The default.                                                                                  |
| `memoryStorage()` | A `Map` in memory, for tests                                                                        |
| Your own          | Any backend implementing the [Storage interface](../kit/storage.md#storage-interface) |

### Choose an extension

Use an existing [plugin](https://kubb.dev/extensions/kind/plugins) when one fits. Otherwise, build one with `kubb/kit`, which ships with `kubb`.

| Extension | Example                          | Start with                                              |
| --------- | -------------------------------- | ------------------------------------------------------- |
| Adapter   | Read a format other than OpenAPI | [Adapters](../kit/adapters.md)            |
| Plugin    | Generate a new kind of file      | [Create a plugin](./creating-plugins.md) |
| Macro     | Tag untagged operations          | [Macros](./macros.md)             |
| Printer   | Print `date` schemas as `Date`   | [Printers](./printers.md)         |
| Resolver  | Move model files into a folder   | [Resolvers](./resolver-customization.md)       |
| Parser    | Emit a new file type             | [Parsers](../kit/parsers.md)              |
| Storage   | Write to a remote store          | [Storage](../kit/storage.md)              |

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

- Migration (5.20 → 5.40): the page moved from `explanation/architecture` to `introduction/architecture`. It now documents templates (`defineTemplate`, v5.23.5, #4741) instead of generators, adds the Lifecycle, Dependencies and ordering, and Choose an extension sections, and links macros / printers / resolvers to `how-to/customize`. The statement "the 3.2 document is not validated" no longer appears, and the Storage section adds that Kubb skips files whose content has not changed. `OperationsNode` was added in v5.24.0 (#4748).
- Migration (5.11 → 5.20): the default parsers now claim `.js` / `.jsx` / `.markdown` in addition to `.ts` / `.tsx` / `.md`, and the OpenAPI adapter reads OpenAPI 3.2 without validating it (docs diff 5.11 → 5.20)
- The former `explanation/extensions` page (extension model and plugin list) now redirects to the Plugins section of this architecture page (merged in #4634). Which extension to use is under "Choose an extension" above; the plugin list is in [introduction](../getting-started/introduction.md).
- Source: https://kubb.dev/docs/5.x/introduction/architecture (`docs/5.x/introduction/architecture.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [concepts-plugins](./concepts-plugins.md)
- [generators](./generators.md)
- [resolvers](./resolvers.md)
- [renderers](./renderers.md)
- [ast](./ast.md)
- [macros](./macros.md)
- [customize](./customize.md)
- [kit/templates](../kit/templates.md)
