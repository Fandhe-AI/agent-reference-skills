# @kubb/plugin-redoc

A plugin that generates a single HTML page documenting an OpenAPI specification with Redoc (based on the plugin-redoc 5.2.19 docs).

The whole specification is embedded in the page, so it can be published to any static host without a build. Viewing needs a network connection (it loads a pinned Redoc bundle from jsDelivr with SRI hash verification, and fonts from Google Fonts).

## Signature / Usage

### Installation

```bash
npm install --save-dev @kubb/plugin-redoc
```

No other plugins or packages are needed. The specification is read through the default OpenAPI adapter `adapterOas`, and it can also be read from other adapters that return an OpenAPI 3 / Swagger 2 document (5.2.19 or later; before that only `adapterOas`).

### Configuration example

```typescript
import { defineConfig } from 'kubb/config'
import { pluginRedoc } from '@kubb/plugin-redoc'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginRedoc({ output: { path: 'docs.html' } }),
  ],
})
```

A single file is written to `src/gen/docs.html`.

## Options / Props

The only option of `pluginRedoc()` is `output`. It does not accept the [common plugin options](https://kubb.dev/docs/5.x/reference/plugin-options).

| Option | Type | Default | Description |
|-----------|-----|----------|------|
| `output` | `{ path: string }` | `{ path: 'docs.html' }` | Output location of the generated Redoc HTML file |
| `output.path` | `string` | `'docs.html'` | File path of the HTML, relative to the global `output.path`. Unlike most plugins, it points to a single file, not a directory. End it with `.html` (otherwise it is written to the exact path without an extension) |

## Notes

- `output.path` is resolved against the global `output.path` (`src/gen/docs.html` in the example above). It is not `./docs/index.html` from the root as in the old example
- Migration (5.2.2 → 5.2.19): the page starts with `<!DOCTYPE html>` (to avoid quirks mode), and the file name follows `output.path`. The OpenAPI document can be read from adapters other than `adapterOas` (it still fails with `KUBB_ADAPTER_REQUIRED` if the document is not OpenAPI 3 / Swagger 2). `@kubb/adapter-oas` is no longer a peer dependency (`@kubb/plugin-redoc` CHANGELOG.md)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-redoc/options (`@kubb/plugin-redoc@5.2.19`, `packages/plugin-redoc/docs/options.md` at tag `@kubb/plugin-redoc@5.2.19` (commit `6ad1803`) of `kubb-labs/plugins`, retrieved 2026-12-10). End `output.path` with the `.html` extension (otherwise the file has no extension)

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [adapter-oas](../adapters/adapter-oas.md)
