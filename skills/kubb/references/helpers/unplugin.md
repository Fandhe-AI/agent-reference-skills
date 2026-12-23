# unplugin-kubb

Kubb コード生成を複数のビルドツールに統合するユニバーサルプラグイン（unplugin ベース）。Vite、webpack、Rollup、Rolldown、Rspack、esbuild、Farm、Nuxt、Astro に対応（kubb@5.20.0 の `packages/unplugin-kubb/README.md` と docs 5.x integrations/* に準拠）。`unplugin-kubb` は `kubb` に同梱され、docs は `kubb/<bundler>` から import する。

Kubb generates once, when the first build starts. Watch rebuilds and later builds that share the plugin reuse that output, so restart the build after you change your spec. Vite, Nuxt, and Astro generate during builds only, not in their development servers. A missing `config` or a failed generation fails the build.

## インストール

docs 5.x は `kubb` と必要なプラグインをインストールする（統合は `kubb` に同梱）。

```bash
npm install -D kubb @kubb/plugin-ts typescript
```

パッケージ README は単体の `unplugin-kubb` を案内している。

```bash
npm install -D unplugin-kubb @kubb/core
```

## 設定オプション

### `config`

- **Type**: `UserConfig` (`{ config?: UserConfig }`)
- **Required**: `false`
- **Description**: Kubb generation config (input, output, plugins, etc.). Import a shared `kubb.config.ts` and pass it. `config` is a single object; the array and function forms that `defineConfig` accepts are not allowed. If omitted, the plugin looks for `kubb.config.*` as the CLI does and builds every config that has an `input`

## import パス

| ビルドツール | docs 5.x（`kubb` 同梱） | パッケージ README（単体） |
|-------------|----------------------|---------------------|
| Vite | `kubb/vite` | `unplugin-kubb/vite` |
| webpack | `kubb/webpack` | `unplugin-kubb/webpack` |
| Rollup | `kubb/rollup` | `unplugin-kubb/rollup` |
| Rolldown | `kubb/rolldown` | `unplugin-kubb/rolldown` |
| Rspack | `kubb/rspack` | `unplugin-kubb/rspack` |
| esbuild | `kubb/esbuild` | `unplugin-kubb/esbuild` |
| Farm | `kubb/farm` | `unplugin-kubb/farm` |
| Nuxt（module） | `kubb/nuxt` | `unplugin-kubb/nuxt` |
| Astro | `kubb/astro` | `unplugin-kubb/astro` |

## ビルドツール別の統合例

### Vite

```typescript
// vite.config.ts
import kubb from 'kubb/vite'
import { defineConfig } from 'vite'
import config from './kubb.config.ts'

export default defineConfig({
  plugins: [kubb({ config })],
})
```

### Rollup

```typescript [rollup.config.ts]
import typescript from '@rollup/plugin-typescript'
import kubb from 'kubb/rollup'
import config from './kubb.config.ts'

export default {
  input: 'src/index.ts',
  plugins: [kubb({ config }), typescript()],
}
```

### Rolldown

```typescript [rolldown.config.ts]
import kubb from 'kubb/rolldown'
import { defineConfig } from 'rolldown'
import config from './kubb.config.ts'

export default defineConfig({
  input: 'src/index.ts',
  plugins: [kubb({ config })],
})
```

### webpack / Rspack

```typescript [webpack.config.ts]
import kubb from 'kubb/webpack'
import config from './kubb.config.ts'

export default {
  plugins: [kubb({ config })],
}
```

Rspack has the same shape with `import kubb from 'kubb/rspack'` (`rspack.config.ts`).

### esbuild

```typescript
import { build } from 'esbuild'
import kubb from 'kubb/esbuild'
import config from './kubb.config.ts'

await build({
  entryPoints: ['src/index.ts'],
  bundle: true,
  outfile: 'dist/bundle.js',
  plugins: [kubb({ config })],
})
```

### Farm

```typescript
// farm.config.ts
import { defineConfig } from '@farmfe/core'
import kubb from 'kubb/farm'
import config from './kubb.config'

export default defineConfig({
  plugins: [kubb({ config })],
})
```

### Nuxt

Vite・webpack・Rspack の各ビルダーで動作する。

```typescript
// nuxt.config.ts
import config from './kubb.config'

export default defineNuxtConfig({
  modules: [['kubb/nuxt', { config }]],
})
```

### Astro

```typescript
// astro.config.mjs
import { defineConfig } from 'astro/config'
import kubb from 'kubb/astro'
import config from './kubb.config'

export default defineConfig({
  integrations: [kubb({ config })],
})
```

### Vue CLI

```javascript
// vue.config.js
const kubb = require('unplugin-kubb/webpack')

module.exports = {
  configureWebpack: {
    plugins: [kubb({ config: { /* ...UserConfig */ } })],
  },
}
```

## Notes

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. The bundler defaults bullet was updated: reporters were removed (5.41.6, #5012).
- Source inconsistency: the official build-tools page of kubb@5.42.0 still says the integrations print "not `json` or `file` reports", although reporters were removed (5.41.6). This page follows docs/5.x/reference/configuration.md ("print only the run summary").
- The Vite / Nuxt / Astro integrations generate **at build time only**. Run `kubb generate` before starting the dev server (importing a spec as a module also works in the Vite dev server). Watch rebuilds reuse the first output, so restart the build when you change the spec or `kubb.config.ts`. If Kubb fails, the build fails
- バンドラー連携は `defineConfig` と同じ既定値を適用し、ビルド中に `output.format` / `output.lint` / `output.postGenerate` を実行する。サマリーのみを表示する。`config` を省略すると連携は CLI と同様に `kubb.config.ts` を読み込み、`*.openapi.yaml` の import も使える（overview の "Import a spec" と integrations の openapi-import ページを参照）
- Migration (5.11 → 5.20): the 5.11.0 docs said bundler integrations apply fewer defaults than the CLI and run no `output.postGenerate`; the 5.20.0 docs state the opposite as above. The changelog records `unplugin-kubb` honoring `output.format`, `output.lint` and `output.postGenerate` (#4196) and applying the `defineConfig` defaults with a printed summary (5.9.4, #4293); it also records `kubb()` without a `config` option loading `kubb.config.ts` (5.12.6, #4402). Official bundler pages now import the config as `./kubb.config.ts` for Vite / Rollup / Rolldown / esbuild; the webpack / Rspack / Farm / Nuxt / Astro pages still say `./kubb.config` (kept verbatim)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools (docs/5.x/integrations/build-tools.md and integrations/build-tools/*.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): The official pages moved from `integrations/<tool>` to `integrations/build-tools/<tool>`, and `integrations/overview` became the entry point for Studio / CI / Build tools / openapi-import / AI assistants. The webpack / Rspack examples import `./kubb.config.ts` (5.20.0 had `./kubb.config`). The Rollup example is used together with `@rollup/plugin-typescript`. The esbuild config file is `build.ts`. If `config` is omitted, every config with an `input` is built (`UnpluginKubbOptions.config` is `config?: UserConfig`, `packages/unplugin-kubb/src/unpluginFactory.ts`, 5.12.6 #4402). Change history: `unplugin-kubb` was fixed in 5.34.0 to load the config `input` as a spec also through symlinked paths (such as `/var` on macOS) (#4916), and in 5.30.0 so that an `enum` inside a function compiles to an object (#4880).
- Import a spec as a module: importing the config's `input` file, or a `*.openapi.yaml` / `*.openapi.yml`, gives the output of all plugins as one module (no files are written, and it works in the Vite dev server).

  ```ts [src/pets.ts]
  import { type Pet, petStatusEnum } from './petStore.openapi.yaml'
  ```

  The config whose `input` matches is used (otherwise the first config without an `input`). Code that plugins write to other files, such as the client runtime, is not included in the module. For `tsc` and editor types, add the official openapi-import (`/docs/5.x/integrations/openapi-import`). openapi-import provides no types for `.json` imports.
- Vue CLI の節は 5.20.0 の README と docs 5.x のどちらにも記載がない（旧版ページ由来で残している）。Vue CLI は webpack ベースのため `webpack` 統合と同じ書き方になる想定
- Rolldown と Farm は v5 で追加された統合
- v5 では config は `kubb/config` の `defineConfig`、`input` は直接指定（`input: { path }` は `KUBB_LEGACY_INPUT`）

## Related

- [cli.md](./cli.md)
- [../getting-started/installation.md](../getting-started/installation.md)
