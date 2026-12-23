# Bundling

Due to its internal architecture based on Worker Threads, Pino cannot be bundled without generating additional files that a bundler must ship alongside the main bundle.

## Required Extra Files

A bundler must ensure the following files are also bundled separately:

- `lib/worker.js` from the `thread-stream` dependency
- `file.js`
- `lib/worker.js`
- Any transport used by the user (like `pino-pretty`)

Once generated, the bundler must inject code that sets `__bundlerPathsOverrides` on `globalThis`, mapping required identifiers to the paths of the generated files (relative to the bundle):

```js
// Inject this using your bundle plugin
globalThis.__bundlerPathsOverrides = {
  'thread-stream-worker': pinoWebpackAbsolutePath('./thread-stream-worker.js'),
  'pino/file': pinoWebpackAbsolutePath('./pino-file.js'),
  'pino-worker': pinoWebpackAbsolutePath('./pino-worker.js'),
  'pino-pretty': pinoWebpackAbsolutePath('./pino-pretty.js'),
}
```

`pino/file`, `pino-worker` and `thread-stream-worker` are required identifiers. Other identifiers are possible depending on user configuration (e.g. custom transports).

## Bundler Plugins

| Plugin | Bundler | Description |
|--------|---------|-------------|
| [pino-webpack-plugin](https://github.com/pinojs/pino-webpack-plugin) | Webpack | Automatically configures `__bundlerPathsOverrides`; no manual setup needed |
| [esbuild-plugin-pino](https://github.com/davipon/esbuild-plugin-pino) | esbuild | Generates the extra Pino files needed for bundling |
| [bun-plugin-pino](https://github.com/vktrl/bun-plugin-pino) | Bun | Generates the extra Pino files needed for bundling |

## Notes

- Bundlers other than Webpack (esbuild, Bun, etc.) still require manual configuration of `__bundlerPathsOverrides` unless using the dedicated plugin listed above.
- Any custom transport used by the application must also be added to the overrides map.
- The Next.js and missing-`pino-pretty` subsections below come from the upstream docs on `main`, added after the v10.4.0 tag. They also apply to pino 10.4.0: `pino` and `pino-pretty` are in the built-in `serverExternalPackages` list at Next.js v16.1.0 and not in the one at v16.0.0, and pino v8.0.0 and later (including v10.4.0) do not `require('pino-pretty')`.
- Source: https://github.com/pinojs/pino/blob/01b320a1d26f109094b0352418a7455c0cf3ed15/docs/bundling.md (commit 01b320a, retrieved 2026-12-23)

### Next.js

Since Next.js 16.1, `pino` and `pino-pretty` are on the built-in list of [`serverExternalPackages`](https://nextjs.org/docs/app/api-reference/config/next-config-js/serverExternalPackages), so they are not bundled into your server code and transports work without extra configuration.

On Next.js 15 and 16.0, pino gets bundled and transports fail at runtime with an error like `Cannot find module '.../lib/worker.js'` (with Turbopack, `next build` can fail as well). Add `pino` to `serverExternalPackages` to fix it:

```javascript
// next.config.mjs
const nextConfig = {
  serverExternalPackages: ['pino']
}

export default nextConfig
```

### Missing `pino-pretty` warning

Pino v7 and older call `require('pino-pretty')` to support the `prettyPrint` option (removed in v8), so bundlers report `Module not found: Can't resolve 'pino-pretty'` when it is not installed. Upgrading to pino v8 or later removes the warning.

If the older pino comes from one of your dependencies, mark `pino-pretty` as external instead. For example, with webpack:

```javascript
module.exports = {
  externals: ['pino-pretty']
}
```

## Related

- [Transports](./transports.md)
