---
source: https://vite.dev/guide/migration#javascript-transforms-by-oxc
---

# Dependency Optimizer & JS Transforms (Rolldown / Oxc)

The dependency optimizer now uses Rolldown instead of esbuild, and JavaScript transformation uses Oxc instead of esbuild. The old `optimizeDeps.esbuildOptions` and `esbuild` options are converted automatically but deprecated.

## Signature / Usage

Inspect the options produced by the compatibility layer from the `configResolved` hook:

```js
const plugin = {
  name: 'log-config',
  configResolved(config) {
    console.log('options', config.optimizeDeps.rolldownOptions)
    // for the esbuild -> oxc layer:
    // console.log('options', config.oxc)
  },
}
```

## Options / Props

`optimizeDeps.esbuildOptions` -> `optimizeDeps.rolldownOptions` (converted automatically):

| esbuildOptions | rolldownOptions |
| --- | --- |
| `minify` | `output.minify` |
| `treeShaking` | `treeshake` |
| `define` | `transform.define` |
| `loader` | `moduleTypes` |
| `preserveSymlinks` | `!resolve.symlinks` |
| `resolveExtensions` | `resolve.extensions` |
| `mainFields` | `resolve.mainFields` |
| `conditions` | `resolve.conditionNames` |
| `keepNames` | `output.keepNames` |
| `platform` | `platform` |
| `plugins` | `plugins` (partial support) |

`esbuild` -> `oxc` (converted automatically):

| esbuild | oxc |
| --- | --- |
| `jsxInject` | `oxc.jsxInject` |
| `include` | `oxc.include` |
| `exclude` | `oxc.exclude` |
| `jsx: 'preserve'` | `oxc.jsx: 'preserve'` |
| `jsx: 'automatic'` | `oxc.jsx: { runtime: 'automatic' }` |
| `jsxImportSource` | `oxc.jsx.importSource` |
| `jsx: 'transform'` | `oxc.jsx: { runtime: 'classic' }` |
| `jsxFactory` | `oxc.jsx.pragma` |
| `jsxFragment` | `oxc.jsx.pragmaFrag` |
| `jsxDev` | `oxc.jsx.development` |
| `jsxSideEffects` | `oxc.jsx.pure` |
| `define` | `oxc.define` |
| `banner` / `footer` | custom plugin using the transform hook |

## Notes

- `optimizeDeps.esbuildOptions` is deprecated and will be removed in the future. Migrate to `optimizeDeps.rolldownOptions`.
- `esbuild` option is deprecated and will be removed in the future. Migrate to `oxc`.
- `esbuild.supported` is not supported by Oxc (see oxc-project/oxc#15373).
- Standard Decorators: before Oxc 0.164.0 / Rolldown 1.6.0 / Vite 8.4.6, standard decorators were not supported and Babel or SWC plugins were the suggested workaround. They are now supported and those plugins can be removed.
- The guide says to set `oxc.exclude: []` to transform standard decorators in dev in JS files.
- From the source at tag `v8.4.6` (not verified by running): `oxcPlugin` defaults `include` to `/\.(m?ts|[jt]sx)$/` and `exclude` to `/\.js$/`, so `oxc.exclude: []` alone does not add `.js` files; `oxc.include` also has to match them. See https://github.com/vitejs/vite/blob/v8.4.6/packages/vite/src/node/plugins/oxc.ts
- Source: https://vite.dev/guide/migration#javascript-transforms-by-oxc (docs at tag `v8.4.6`, fetched 2026-12-26)
- esbuild fallbacks: `esbuild` is no longer directly used by Vite and is now an optional dependency. A plugin that uses `transformWithEsbuild` requires `esbuild` installed as a `devDependency`. `transformWithEsbuild` is deprecated and will be removed; migrate to `transformWithOxc`.
- Migration (v7 -> v8): see also `config-dev/optimize-deps-rolldown-esbuild-options.md`, `config-shared/oxc-esbuild.md` and `javascript-api/transform-with-oxc-esbuild.md`.

## Related

- [migration-v7-overview.md](./migration-v7-overview.md)
- [migration-minify-interop.md](./migration-minify-interop.md)
- [../config-dev/optimize-deps-rolldown-esbuild-options.md](../config-dev/optimize-deps-rolldown-esbuild-options.md)
- [../config-shared/oxc-esbuild.md](../config-shared/oxc-esbuild.md)
