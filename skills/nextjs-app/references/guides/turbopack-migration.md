# Migrating from webpack to Turbopack

Turbopack is the default bundler for `next dev` and `next build` since Next.js 16. Replace custom webpack loaders, aliases, and plugins with Turbopack options or Next.js features (App Router and Pages Router, Next.js 16 and later).

## Signature / Usage

A `webpack()` callback with an alias and a loader rule:

```js filename="next.config.js"
const path = require('node:path')
const withBundleAnalyzer = require('@next/bundle-analyzer')({
  enabled: process.env.ANALYZE === 'true',
})

/** @type {import('next').NextConfig} */
const nextConfig = {
  webpack(config) {
    config.resolve.alias['app-title'] = path.resolve(
      __dirname,
      'src/format-title.js'
    )

    config.module.rules.push({
      test: /\.banner$/,
      include: path.resolve(__dirname, 'src'),
      use: [require.resolve('./loaders/banner-loader.cjs')],
    })

    return config
  },
}

module.exports = withBundleAnalyzer(nextConfig)
```

The equivalent Turbopack configuration (the loader itself does not change):

```js filename="next.config.js"
/** @type {import('next').NextConfig} */
const nextConfig = {
  turbopack: {
    resolveAlias: {
      'app-title': './src/format-title.js',
    },
    rules: {
      './src/**/*.banner': {
        loaders: [require.resolve('./loaders/banner-loader.cjs')],
        as: '*.js',
      },
    },
  },
}

module.exports = nextConfig
```

`DefinePlugin` to `compiler.define`:

```js filename="next.config.js (before)"
module.exports = {
  webpack(config, { webpack }) {
    config.plugins.push(
      new webpack.DefinePlugin({
        __APP_VERSION__: JSON.stringify('1.4.0'),
        'process.env.RELEASE_CHANNEL': JSON.stringify('stable'),
        __MAX_ITEMS__: 25,
      })
    )
    return config
  },
}
```

```js filename="next.config.js (after)"
module.exports = {
  compiler: {
    define: {
      __APP_VERSION__: '1.4.0',
      'process.env.RELEASE_CHANNEL': 'stable',
      __MAX_ITEMS__: 25,
    },
  },
}
```

Browser-only stub for a Node.js module:

```js filename="next.config.js"
module.exports = {
  turbopack: {
    resolveAlias: {
      // Next.js 16.4+: resolves to an empty stub in browser bundles only
      fs: { browser: false },
      // On Next.js 16.0–16.3, point to a local empty file instead:
      // fs: { browser: './lib/empty.js' },
    },
  },
}
```

SVGR component imports and `?url` imports (16.2+):

```ts filename="next.config.ts"
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  turbopack: {
    rules: {
      './src/icons/**/*.svg': [
        {
          condition: { query: '?url' },
          type: 'asset',
        },
        {
          condition: { not: { query: '?url' } },
          loaders: ['@svgr/webpack'],
          as: '*.js',
        },
      ],
    },
  },
}

export default nextConfig
```

## Options / Props

| webpack | Turbopack replacement |
| --- | --- |
| `resolve.alias` | `turbopack.resolveAlias` (bare keys match exact specifiers only; add `'@x/*'` for subpaths); local source aliases via `tsconfig.json` `paths` |
| `resolve.extensions` | `turbopack.resolveExtensions` (replaces the default list) |
| `resolve.fallback: { fs: false }` | Move to server-only code, or `resolveAlias: { fs: { browser: false } }` (16.4+; earlier 16.x: point `browser` to an empty file) |
| `ts-loader`, `swc-loader`, `esbuild-loader`, `cache-loader`, `thread-loader` | Remove for standard JS/TS; keep a scoped rule only for custom TypeScript transformers |
| `css-loader`, `style-loader`, `MiniCssExtractPlugin`, `sass-loader`, `postcss-loader` | Built-in CSS, CSS Modules, Sass (`sassOptions`; no custom `functions`) and `postcss.config.*` |
| `babel-loader` | Built-in compiler; Babel config is detected automatically on 16+ |
| `@svgr/webpack`, `yaml-loader`, `graphql-tag/loader` | Reuse in `turbopack.rules` with `as: '*.js'` |
| `raw-loader`, `asset/source` | `type: 'text'` rule (16.4+) or `with { type: 'text' }` (16.3+) |
| `file-loader`, `asset/resource` | `type: 'asset'` rule (16.2+) |
| `json-loader`, `node-loader` | `type: 'json'` (16.4+) or `type: 'bytes'` (16.2+); native addons via a package in `serverExternalPackages` |
| `null-loader`, `ignore-loader` | `resolveAlias: { pkg: false }` (16.4+), or a small loader returning `export {}` with `as: '*.mjs'` |
| `oneOf`, `resourceQuery`, `include`, `exclude` | Path globs and rule conditions (`condition.query`, 16.2+); `oneOf` is not supported, so make conditions mutually exclusive |
| `require.context` | Works for literal and regex calls (no 4th `mode` argument); prefer `import.meta.glob` (16.3+) |
| `TsConfigPathsPlugin` | Remove; `paths` and `baseUrl` are read automatically |
| `DefinePlugin` | `compiler.define` / `compiler.defineServer` (literal values, no `JSON.stringify`; numbers and booleans from 16.2.4) |
| `EnvironmentPlugin`, `dotenv-webpack` | Next.js environment variables (`NEXT_PUBLIC_` for browser values) |
| `ProvidePlugin`, `NormalModuleReplacementPlugin` | Explicit imports; `turbopack.resolveAlias` for simple substitutions |
| `externals` / `webpack-node-externals` | `serverExternalPackages` |
| `next-transpile-modules` | `transpilePackages` |
| `@next/bundle-analyzer` | `next analyze` or `next build --analyze` (16.4+); `next experimental-analyze` on earlier 16.x |
| Workbox / `next-pwa` plugins | `new URL('./service-worker.js', import.meta.url)` registration (16.3+) or a separate Workbox build step |
| `@sentry/webpack-plugin` | `@sentry/nextjs` `withSentryConfig` |
| `devtool` / `SourceMapDevToolPlugin` | `productionBrowserSourceMaps` (public maps), or upload with `turbopack.debugIds: true` |
| `ESLintWebpackPlugin`, `ForkTsCheckerWebpackPlugin` | ESLint CLI as a separate script; Next.js production type checking |
| `CopyWebpackPlugin`, `webpack-virtual-modules` | Put files in `public/`; generate modules on disk before `next dev` / `next build` |
| `optimization.splitChunks`, custom minimizers | Start with defaults and measure; experimental `turbopackChunking` |

## Notes

- Turbopack does not support the webpack plugin API. Remove the `webpack()` callback (check config wrappers too), then remove `--webpack` flags from scripts.
- Before editing, record baseline behavior with `next dev --webpack` and `next build --webpack`. A custom server can select webpack through `next({ dev, webpack })`.
- Loader options must survive a JSON round trip. Put functions or regular expressions in a config file the loader reads, or in a local wrapper loader.
- Scope loader rules narrowly (usually with `condition: { not: 'foreign' }`); webpack loaders cost much more per file in Turbopack.
- `as: '*.js'` renames the output and re-runs matching rules; use `'*.cjs'` for CommonJS output in `"type": "module"` projects. `type: 'ecmascript'` (16.2+) selects JavaScript without running further rules. Do not combine `as` and `type` in one rule.
- Inline import attributes: `with { turbopackLoader, turbopackAs }` (16.2+). The guide lists standalone `turbopackModuleType` / `turbopackAs` as 16.6+, which is not released as a stable version at v16.5.3.
- Loader `this.fs.stat` and loader `utils` support was added in 16.5.
- A passing build does not prove runtime parity: confirm `(Turbopack)` in both logs, test rendered output and asset URLs, live edits, and the packaged deployment artifact.
- Source: https://nextjs.org/docs/app/guides/migrating/turbopack (v16.5.3)

## Related

- [Turbopack](../api-reference/misc/turbopack.md)
- [Custom Webpack](./custom-webpack.md)
- [Package Bundling](./package-bundling.md)
- [Bundling options](../api-reference/config/bundling.md)
