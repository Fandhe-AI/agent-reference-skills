# unplugin-kubb

## Signature / Usage

`unplugin-kubb` ships with `kubb` and runs your `kubb.config.ts` when a build starts.

| Tool                                                    | Import          | Config file          |
| ------------------------------------------------------- | --------------- | -------------------- |
| [Vite](https://kubb.dev/docs/5.x/integrations/build-tools/vite)         | `kubb/vite`     | `vite.config.ts`     |
| [webpack](https://kubb.dev/docs/5.x/integrations/build-tools/webpack)   | `kubb/webpack`  | `webpack.config.ts`  |
| [Rspack](https://kubb.dev/docs/5.x/integrations/build-tools/rspack)     | `kubb/rspack`   | `rspack.config.ts`   |
| [Rollup](https://kubb.dev/docs/5.x/integrations/build-tools/rollup)     | `kubb/rollup`   | `rollup.config.ts`   |
| [Rolldown](https://kubb.dev/docs/5.x/integrations/build-tools/rolldown) | `kubb/rolldown` | `rolldown.config.ts` |
| [esbuild](https://kubb.dev/docs/5.x/integrations/build-tools/esbuild)   | `kubb/esbuild`  | `build.ts`           |
| [Farm](https://kubb.dev/docs/5.x/integrations/build-tools/farm)         | `kubb/farm`     | `farm.config.ts`     |
| [Nuxt](https://kubb.dev/docs/5.x/integrations/build-tools/nuxt)         | `kubb/nuxt`     | `nuxt.config.ts`     |
| [Astro](https://kubb.dev/docs/5.x/integrations/build-tools/astro)       | `kubb/astro`    | `astro.config.mjs`   |

> [!IMPORTANT]
> Kubb does not run in the Vite, Nuxt, or Astro dev server. Run `kubb generate` before starting one.

### How the build runs Kubb

- It applies the `defineConfig` [defaults](../reference/configuration.md#defaults) and runs `output.format`, `lint`, and `postGenerate`.
- It prints only the summary, not `json` or `file` reports.
- Watch rebuilds reuse the first output, so restart after changing the spec or config.
- A Kubb failure fails the build.

### Import a spec as a module

Importing a config's `input` or any `*.openapi.yaml`/`.yml` file returns every plugin's output as one module, without files, even in the Vite dev server.

- It uses the config whose `input` is that spec, else the first config without `input`.
- Code a plugin writes to a separate file, such as a client runtime, is excluded.
- An `input` file loads whatever its name, such as `api.openapi.json`, but [openapi-import](../integrations/openapi-import.md) cannot type a `.json` import.

### Generate code from your API spec with Vite

`kubb/vite` runs your `kubb.config.ts` once, before `vite build` continues. Build tool plugins covers the `config` option and how the build runs Kubb.

> [!IMPORTANT]
> Kubb runs on `vite build` only, not in the dev server. Run `kubb generate` before `vite dev`.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `vite.config.ts`

```typescript [vite.config.ts]
import kubb from 'kubb/vite'
import { defineConfig } from 'vite'
import config from './kubb.config.ts'

export default defineConfig({
  plugins: [kubb({ config })],
})
```

#### Run the build

Run `vite build`.

### Generate code from your API spec with webpack

`kubb/webpack` runs your `kubb.config.ts` once, before the webpack build continues. Build tool plugins covers the `config` option and how the build runs Kubb.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `webpack.config.ts`

```typescript [webpack.config.ts]
import kubb from 'kubb/webpack'
import config from './kubb.config.ts'

export default {
  plugins: [kubb({ config })],
}
```

#### Run the build

Run `webpack`.

### Generate code from your API spec with Rollup

`kubb/rollup` runs your `kubb.config.ts` once, before the Rollup build continues. Build tool plugins covers the `config` option and how the build runs Kubb.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md), and add `@rollup/plugin-typescript`, `tslib`, and `typescript` as dev dependencies to compile `src/index.ts` and `rollup.config.ts`.

#### Add Kubb to `rollup.config.ts`

```typescript [rollup.config.ts]
import typescript from '@rollup/plugin-typescript'
import kubb from 'kubb/rollup'
import config from './kubb.config.ts'

export default {
  input: 'src/index.ts',
  plugins: [kubb({ config }), typescript()],
}
```

Add `rollup.config.ts` to `include` in `tsconfig.json`, such as `"include": ["src/**/*", "rollup.config.ts"]`, so the TypeScript plugin compiles it.

#### Run the build

Run `rollup -c rollup.config.ts --configPlugin typescript`. `--configPlugin typescript` compiles the config, since Rollup loads only `.js`, `.mjs`, and `.cjs` configs by default.

### Generate code from your API spec with esbuild

`kubb/esbuild` runs your `kubb.config.ts` once, before the esbuild build continues. Build tool plugins covers the `config` option and how the build runs Kubb.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `build.ts`

```typescript [build.ts]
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

#### Run the build

Run your build script, such as `node build.ts`.

### Generate code from your API spec with Rolldown

`kubb/rolldown` runs your `kubb.config.ts` once, before the Rolldown build continues. Build tool plugins covers the `config` option and how the build runs Kubb.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `rolldown.config.ts`

```typescript [rolldown.config.ts]
import kubb from 'kubb/rolldown'
import { defineConfig } from 'rolldown'
import config from './kubb.config.ts'

export default defineConfig({
  input: 'src/index.ts',
  plugins: [kubb({ config })],
})
```

#### Run the build

Run `rolldown -c`.

### Generate code from your API spec with Rspack

`kubb/rspack` runs your `kubb.config.ts` once, before `rspack build` continues. Build tool plugins covers the `config` option and how the build runs Kubb.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `rspack.config.ts`

```typescript [rspack.config.ts]
import kubb from 'kubb/rspack'
import config from './kubb.config.ts'

export default {
  plugins: [kubb({ config })],
}
```

#### Run the build

Run `rspack build`.

### Generate code from your API spec with Farm

`kubb/farm` runs your `kubb.config.ts` once, before `farm build` continues. Build tool plugins covers the `config` option and how the build runs Kubb.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `farm.config.ts`

```typescript [farm.config.ts]
import { defineConfig } from '@farmfe/core'
import kubb from 'kubb/farm'
import config from './kubb.config'

export default defineConfig({
  plugins: [kubb({ config })],
})
```

#### Run the build

Run `farm build`.

### Generate code from your API spec with Nuxt

`kubb/nuxt` runs your `kubb.config.ts` once, in the client build, which runs before the server build. Build tool plugins covers the `config` option and how the build runs Kubb.

> [!IMPORTANT]
> The module works with the Vite, webpack, and Rspack builders, and skips `nuxt dev`. Run `kubb generate` before you start the dev server.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `nuxt.config.ts`

```typescript [nuxt.config.ts]
import config from './kubb.config'

export default defineNuxtConfig({
  modules: [['kubb/nuxt', { config }]],
})
```

#### Run the build

Run `nuxt build`.

### Generate code from your API spec with Astro

`kubb/astro` runs your `kubb.config.ts` once, before `astro build` continues. Build tool plugins covers the `config` option and how the build runs Kubb.

> [!IMPORTANT]
> The integration adds the Vite plugin to Astro, so Kubb runs on `astro build` only. Run `kubb generate` before `astro dev`.

#### Install Kubb and your plugins

Follow [Installation](../getting-started/installation.md).

#### Add Kubb to `astro.config.mjs`

```js [astro.config.mjs]
import { defineConfig } from 'astro/config'
import kubb from 'kubb/astro'
import config from './kubb.config'

export default defineConfig({
  integrations: [kubb({ config })],
})
```

#### Run the build

Run `astro build`.

## Options / Props

### The `config` option

**`config`** — Type: `UserConfig`

One config object, not an array or a function. Without it, the plugin loads `kubb.config.ts` like the CLI and builds each config that has an `input`.

## Notes

- Migration (5.11 → 5.20): the 5.11.0 docs said bundler integrations apply fewer defaults than the CLI and run no `output.postGenerate`; the 5.20.0 docs state the opposite as above. The changelog records `unplugin-kubb` honoring `output.format`, `output.lint` and `output.postGenerate` (#4196) and applying the `defineConfig` defaults with a printed summary (5.9.4, #4293); it also records `kubb()` without a `config` option loading `kubb.config.ts` (5.12.6, #4402). Official bundler pages now import the config as `./kubb.config.ts` for Vite / Rollup / Rolldown / esbuild; the webpack / Rspack / Farm / Nuxt / Astro pages still say `./kubb.config` (kept verbatim)
- Migration (5.20 → 5.40): The official pages moved from `integrations/<tool>` to `integrations/build-tools/<tool>`, and `integrations/overview` became the entry point for Studio / CI / Build tools / openapi-import / AI assistants. The webpack / Rspack examples import `./kubb.config.ts` (5.20.0 had `./kubb.config`). The Rollup example is used together with `@rollup/plugin-typescript`. The esbuild config file is `build.ts`. If `config` is omitted, every config with an `input` is built (`UnpluginKubbOptions.config` is `config?: UserConfig`, `packages/unplugin-kubb/src/unpluginFactory.ts`, 5.12.6 #4402). Change history: `unplugin-kubb` was fixed in 5.34.0 to load the config `input` as a spec also through symlinked paths (such as `/var` on macOS) (#4916), and in 5.30.0 so that an `enum` inside a function compiles to an object (#4880).
- Source inconsistency: the build-tools page of `kubb@5.43.0` still says the integrations print "not `json` or `file` reports", although reporters were removed (5.41.6, #5012).
- Source: https://kubb.dev/docs/5.x/integrations/build-tools (`docs/5.x/integrations/build-tools.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/vite (`docs/5.x/integrations/build-tools/vite.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/webpack (`docs/5.x/integrations/build-tools/webpack.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/rollup (`docs/5.x/integrations/build-tools/rollup.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/esbuild (`docs/5.x/integrations/build-tools/esbuild.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/rolldown (`docs/5.x/integrations/build-tools/rolldown.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/rspack (`docs/5.x/integrations/build-tools/rspack.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/farm (`docs/5.x/integrations/build-tools/farm.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/nuxt (`docs/5.x/integrations/build-tools/nuxt.md` of `kubb@5.43.0`, retrieved 2026-12-26)
- Source: https://kubb.dev/docs/5.x/integrations/build-tools/astro (`docs/5.x/integrations/build-tools/astro.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [cli.md](./cli.md)
- [../getting-started/installation.md](../getting-started/installation.md)
