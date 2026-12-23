# @kubb/core

Kubb's core engine (plugin driver, file manager and build control layer). Based on `packages/core/README.md` and the docs 5.x reference/kit/engine page.

## Signature / Usage

Core engine for Kubb's plugin-based code generation system. It provides `createKubb`, the plugin `Driver`, `definePlugin`, `defineExtension`, the built-in storages (`fsStorage`, `memoryStorage`), and `Diagnostics`. Every Kubb plugin runs on it. It is an internal library: install the `kubb` meta-package instead. It provides `defineConfig`, and its `kubb/kit` subpath re-exports the authoring surface of this package for plugins, templates, resolvers, parsers, and adapters.

```bash
npm install -D kubb
```

`createKubb` can be imported from `@kubb/core` for a bare engine without package defaults. `createKubb` from `kubb` and `defineConfig` from `kubb/config` apply the package defaults (OpenAPI adapter, parsers, barrel plugin).

```typescript
import { createKubb } from '@kubb/core'
```

### Cancellation

`createKubb` accepts an `AbortSignal`. The engine checks it before setup, while it parses input and normalizes plugins, and before each generated-file write. Plugin authors receive the same signal in their template context when they need to stop their own asynchronous work.

## Notes

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. Migration: `createReporter`, `cliReporter`, `jsonReporter`, and the `Reporter` types were removed from `@kubb/core`; `printSummary` prints one config's summary (5.41.6, #5012).
- `defineConfig` is imported from `kubb/config` in v5, not from `@kubb/core`
- The v4 `build({ config })` function and its `{ error, files, driver }` result are not documented in the 5.40.0 README. Use `createKubb(...).safeBuild()` which returns `{ files, storage, diagnostics, input, sources }` (`driver` is deprecated) (see samples/programmatic-build.md and kit-api.md)
- The previous page listed the storage helpers (`defineStorage`, `fsStorage`, `memoryStorage`) and `URLPath` as `@kubb/core` exports (v4.36.0+ / v4.36.1+). The 5.40.0 core README lists `fsStorage` and `memoryStorage` among the built-in storages of `@kubb/core`, but authoring helpers are imported from `kubb/kit` in v5 (migration guide: "Move to top-level `storage` and import helpers from `kubb/kit`"; see ../kit/storage.md)
- `createKubb` takes an optional second argument with `hooks` (a shared `Hookable<KubbHooks>`), `signal` (an `AbortSignal`), and `harness` (what the input may make Kubb read; built with `createHarness`, it wins over the config's `security` option; it replaces the 5.20 `fileRefs` option). To build every config of a `defineConfig([...])` array, use the static `Kubb.generate(configs)` from `@kubb/core`, which `kubb generate` runs; it yields one result per config and a failed config does not stop the others (docs 5.x reference/kit/engine, see ../kit/engine.md)
- Source: https://kubb.dev/docs/5.x/reference/kit/engine and packages/core/README.md of kubb@5.40.0 (`kubb-labs/kubb` tag `kubb@5.40.0`, commit `490d839`, retrieved 2026-12-10)
- Migration (5.11 → 5.20): `BuildOutput` and `GenerateResult` gained `input` (the parsed `InputNode`, or `null`), and `kubb.storage` is now the configured storage backend available right after `createKubb` (docs diff 5.11 → 5.20)
- Migration (5.20 → 5.40): the README now lists `createKubb`, the plugin `Driver` (formerly `KubbDriver`), `definePlugin`, `defineExtension`, `fsStorage` / `memoryStorage`, the reporters `cliReporter` / `jsonReporter`, and `Diagnostics`; it no longer mentions `defineMiddleware` or the file manager. The install command is `npm install -D kubb` (not `@kubb/core`). "Generator context" became "template context"

## Related

- [overview.md](./overview.md)
- [../reference/kit-api.md](../reference/kit-api.md)
- [../getting-started/quick-start.md](../getting-started/quick-start.md)
