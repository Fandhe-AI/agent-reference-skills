# Plugin overview

Kubb's extension model (adapter / plugin / macro / resolver / printer / parser / storage) and the plugin list (based on the docs 5.x explanation/extensions page; in 5.40.0 the original page was removed and its content is spread across introduction/architecture, reference/kit/extensions and how-to/customize).

## Signature / Usage

### Choosing an extension

Use an existing plugin when it generates the output you need. To add an output or replace a pipeline layer, build on `kubb/kit`, a subpath of the `kubb` package.

| What to change | Extension | Reason |
| --- | --- | --- |
| Input format | Adapter | Translate the format into Kubb's shared AST |
| Schema meaning before generation | Macro | Transform nodes before the plugin processes them |
| Generated names or paths | Resolver | Keep declarations and imports consistent |
| Code emitted for a schema type | Printer | Change one output target without changing the input model |
| A new kind of output | Plugin and templates | Choose the files and content to generate |
| File syntax or assembly | Parser | Convert emitted nodes into source text |
| Where files are stored | Storage | Reuse generation with another destination |

Macros run before printer handlers, so a macro change is visible to every output target while a printer change stays in one.

### Plugins

A plugin factory returns a name, options, and lifecycle hooks. It registers templates and a resolver during `kubb:plugin:setup`, then produces files during generation. Setup runs once per plugin.

### Dependencies and order

Declared dependencies run before their dependents. Kubb uses `enforce: 'pre'`, normal plugins, then `enforce: 'post'` and declaration order to break ties. Dependencies take priority over `enforce`. A plugin declares its dependencies as a record keyed by plugin name. A missing required entry fails the run with `KUBB_MISSING_DEPENDENCY` before any plugin runs, and an `optional: true` entry is skipped when its plugin is missing. Post-enforced plugins can process other plugins' emitted files; the built-in barrel plugin uses this to generate re-exports.

### Templates / Resolvers / Macros / Printers / Renderers

- **Templates** (`defineTemplate` + `addTemplate`, `kind` is `Schema` / `Operation` / `Operations`) turn AST nodes of one kind into files. `render` returns JSX for a renderer, or `FileNode`s
- **Resolvers** determine identifiers, filenames, and paths. The plugin's `resolver` option patches its defaults
- **Macros** rewrite the AST before generation. **Printers** turn schema nodes into output for one target (TypeScript types, Zod expressions)
- **Renderers**: `kubb/jsx` provides the JSX renderer without React. Pass another renderer with `addTemplate(template, { renderer })`

### Plugin list

| Category | Packages |
| --- | --- |
| Type generation | `@kubb/plugin-ts` |
| HTTP client | `@kubb/plugin-axios` / `@kubb/plugin-fetch` / `@kubb/plugin-client` (typed functions that call a client module you write) |
| Data fetching | `@kubb/plugin-react-query` / `@kubb/plugin-vue-query` / `@kubb/plugin-swr` |
| Validation and mocks | `@kubb/plugin-zod` / `@kubb/plugin-faker` / `@kubb/plugin-msw` |
| Testing and docs | `@kubb/plugin-cypress` / `@kubb/plugin-redoc` |
| AI integration | `@kubb/plugin-mcp` |
| Output layout | `@kubb/plugin-barrel` (built in) |

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'

export default defineConfig({
  input: './petstore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginAxios()],
})
```

## Notes

- v5: plugin sources moved to kubb-labs/plugins with independent versions per plugin. Package names are unchanged
- v5: `@kubb/plugin-solid-query` and `@kubb/plugin-svelte-query` are removed with no replacement (last 4.39.3)
- v5: `@kubb/plugin-oas` is replaced by `adapterOas`, which `defineConfig` supplies by default together with the TypeScript/TSX/Markdown parsers and a barrel plugin
- v5: `@kubb/plugin-client` role changed; use `pluginAxios()` / `pluginFetch()` for Axios / Fetch clients
- Plugins `@kubb/plugin-ky` (0.7.4) and `@kubb/plugin-valibot` (0.4.13) also exist in kubb-labs/plugins (retrieved 2026-12-10); this skill has no page for them
- Source: https://kubb.dev/docs/5.x/explanation/extensions (docs/5.x/explanation/extensions.md of kubb@5.20.0, retrieved 2026-11-14). The page does not exist in the 5.40.0 docs (`kubb-labs/kubb` tag `kubb@5.40.0`, commit `490d839`, retrieved 2026-12-10); its content moved to https://kubb.dev/docs/5.x/introduction/architecture, https://kubb.dev/docs/5.x/reference/kit/extensions and https://kubb.dev/docs/5.x/how-to/customize
- Migration (5.20 → 5.40): Generators are now Templates (`defineTemplate` / `addTemplate`; `defineGenerator` is deprecated; see ../kit/templates.md). The lifecycle summary in the 5.40.0 architecture page: the adapter parses the spec, each plugin's `setup` and `kubb:plugin:setup` run once in plugin order, Kubb walks the AST once (schemas first) through macros and `include` / `exclude` / `override`, each plugin's `operations` handler runs, then files are written through the parsers and storage
- Extensions are also installable from the Kubb registry via `kubb add <extension>`

## Related

- [core.md](./core.md)
- [README.md](./README.md)
- [../guides/migration-guide.md](../guides/migration-guide.md)
