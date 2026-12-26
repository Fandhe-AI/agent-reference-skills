# @kubb/plugin-redoc

## Signature / Usage

The Redoc plugin generates one Redoc HTML page with your OpenAPI spec embedded. Publish it to any static host without a build step.

> [!NOTE]
> Viewing the page needs network access. It loads a pinned Redoc bundle from jsDelivr, checked with a Subresource Integrity hash, and fonts from Google Fonts.

### Setup

- No other plugins or packages are needed.
- The adapter must produce a document with a string `openapi` or `swagger` field, as the default `adapterOas` does. Otherwise the build fails with `KUBB_ADAPTER_REQUIRED`.

### Options worth knowing

| Option                                                                                 | Default       | What it does                                                                                             |
| -------------------------------------------------------------------------------------- | ------------- | -------------------------------------------------------------------------------------------------------- |
| [`output.path`](#outputpath) | `'docs.html'` | Path of the HTML file, relative to the root `output.path`. End it with `.html`, because it names a file. |

The plugin has no other options.

### Example

This config writes the page to `src/gen/docs.html`, titled with the spec's `info.title`.

```typescript [kubb.config.ts]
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

## Options / Props

`pluginRedoc()` takes one option, the path of the HTML file it writes. It takes none of the [shared plugin options](../reference/plugin-options.md).

| Option                         | Purpose                         | Default                 |
| ------------------------------ | ------------------------------- | ----------------------- |
| [`output`](#output)            | Where the HTML file is written. | `{ path: 'docs.html' }` |
| ↳ [`output.path`](#outputpath) | File path of the HTML page.     | `'docs.html'`           |

### Option details

#### output

Unlike the shared `output` option, it takes only `path`.

|          |                         |
| -------- | ----------------------- |
| Type     | `{ path: string }`      |
| Required | `false`                 |
| Default  | `{ path: 'docs.html' }` |

##### output.path

File path of the HTML page, resolved against the root `output.path`. It names a file, not a folder.

|          |               |
| -------- | ------------- |
| Type     | `string`      |
| Required | `false`       |
| Default  | `'docs.html'` |

| `output.path`      | Root `output.path` | Writes                                      |
| ------------------ | ------------------ | ------------------------------------------- |
| `'docs.html'`      | `'./src/gen'`      | `src/gen/docs.html`                         |
| `'api/index.html'` | `'./src/gen'`      | `src/gen/api/index.html`                    |
| `'docs'`           | `'./src/gen'`      | `src/gen/docs`, a file without an extension |

## Notes

- Migration (5.2.2 → 5.2.19): the page starts with `<!DOCTYPE html>` (to avoid quirks mode), and the file name follows `output.path`. The OpenAPI document can be read from adapters other than `adapterOas` (it still fails with `KUBB_ADAPTER_REQUIRED` if the document is not OpenAPI 3 / Swagger 2). `@kubb/adapter-oas` is no longer a peer dependency (`@kubb/plugin-redoc` CHANGELOG.md)
- Migration (5.2.19 → 5.2.22): the CHANGELOG records no option change for this plugin (dependency and Kubb updates, docs).
- Carried over from the previous revision of this page (`@kubb/plugin-redoc@5.2.19`), not re-checked against the current docs: `output.path` is resolved against the global `output.path` (`src/gen/docs.html` in the example above). It is not `./docs/index.html` from the root as in the old example
- Source: https://kubb.dev/extensions/kubb-labs/plugin-redoc/overview (`packages/plugin-redoc/docs/overview.md` of `@kubb/plugin-redoc@5.2.22`, retrieved 2026-12-26)
- Source: https://kubb.dev/extensions/kubb-labs/plugin-redoc/options (`packages/plugin-redoc/docs/options.md` of `@kubb/plugin-redoc@5.2.22`, retrieved 2026-12-26)

## Related

- [@kubb/plugin-ts](./plugin-ts.md)
- [adapter-oas](../adapters/adapter-oas.md)
