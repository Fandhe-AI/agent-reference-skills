# openapi-import

## Signature / Usage

[`openapi-import`](https://github.com/kubb-labs/openapi-import) imports a spec as a module holding your plugins' output, without generated files:

```ts
import { type Pet, petStatusEnum } from './petStore.openapi.yaml'
```

As a [TypeScript content mapper](https://github.com/microsoft/typescript-go/pull/4712), it lets `tsc` and your editor type-check the output. Go to definition jumps to the spec key, and renaming a schema type renames it. Your [bundler](#load-the-spec-at-run-time) supplies the values at run time.

> [!WARNING]
> `openapi-import` is experimental. It needs TypeScript 7.1.0-beta or later with `--runExternalCode`.

### Install openapi-import

```shell [pnpm]
pnpm add -D kubb openapi-import typescript@beta
```

```shell [npm]
npm install -D kubb openapi-import typescript@beta
```

### Register the content mapper

Add the mapper to `tsconfig.json` and name the spec `<name>.openapi.yaml`:

```json [tsconfig.json]
{
  "compilerOptions": { "module": "ESNext", "moduleResolution": "Bundler", "noEmit": true },
  "contentMappers": [{ "package": "openapi-import", "extensions": [".openapi.yaml", ".openapi.yml"] }],
  "include": ["./src/**/*"]
}
```

### Run the type check

```shell [pnpm]
pnpm tsc --noEmit --runExternalCode
```

```shell [npm]
node node_modules/typescript/bin/tsc --noEmit --runExternalCode
```

With npm, a bare `tsc` runs TypeScript 6. VS Code passes `--runExternalCode` only in trusted workspaces.

The [README](https://github.com/kubb-labs/openapi-import#what-you-can-import) lists the type each schema and operation becomes.

### Choose the plugins

Without a `kubb.config.ts`, only `@kubb/plugin-ts` runs. To set options or add plugins, write a config and install its plugins:

```ts [kubb.config.ts]
import { pluginTs } from '@kubb/plugin-ts'
import { defineConfig } from 'kubb/config'

export default defineConfig({ output: { path: './src/gen' }, plugins: [pluginTs()] })
```

- Put the config beside `tsconfig.json` or above it, and add its path to `include`, such as `../kubb.config.ts`. It reloads on change.
- With several configs, a spec picks one as [a build tool import](../helpers/unplugin.md#import-a-spec-as-a-module) does.

### Load the spec at run time

TypeScript does not emit the spec as JavaScript, so values such as `petStatusEnum` need a bundler. Add `kubb()` from any [build tool](../helpers/unplugin.md), such as `kubb/vite`, without a `config` option, so it reads the same `kubb.config.ts` as `tsc`.

- The bundler needs a `kubb.config.ts`, or the import fails with `Config is not set`, though `tsc` falls back to `@kubb/plugin-ts`.
- A config with an `input` also writes files at build time. Leave `input` out to only import specs.
- The bundler reads `kubb.config.ts` once, so restart it after changes.

### Limits

- Code a plugin writes to a separate file, such as a client runtime, is left out. Point imports like the client's `importPath` at a package.
- Files that `kubb.config.ts` imports are not watched, so restart the TypeScript server after changing them.
- A changed spec runs a full Kubb build: about 0.4 s for 10 KB and 2.6 s for 1.4 MB.

The [README](https://github.com/kubb-labs/openapi-import#limits) lists editor and `$ref` limits, and [`examples/pet-store`](https://github.com/kubb-labs/openapi-import/tree/main/examples/pet-store) is a working setup.

## Notes

- Migration (5.11 → 5.20): the `*.openapi.yaml` import via `kubb()` without a `config` option was added in 5.12.6 (unplugin-kubb, #4402), and `root` defaults to the folder of `kubb.config.ts` with a `*.openapi.yaml` import using only a config whose `input` is that spec in 5.12.7 (#4409). The `openapi-import` page itself is new in the 5.20.0 docs
- Migration (5.20 → 5.40): the official page adds the flow diagram, the sentence that only `@kubb/plugin-ts` runs without a `kubb.config.ts`, the config placement rule (next to `tsconfig.json` or in a parent folder), and the selection rule for several configs (the config whose `input` is that spec, or else the first config without an `input`); the page's steps and examples are otherwise unchanged (docs diff 5.20 → 5.40, not recorded in the changelog). The 5.20 text said a spec uses "the one whose `input` matches it" and that the mapper "finds the config like the CLI does"; both were replaced by the 5.40.0 wording. The 5.40.0 page links "Build tools" to `/docs/5.x/integrations/build-tools` (not in this category) instead of the Vite page
- Source: https://kubb.dev/docs/5.x/integrations/openapi-import (`docs/5.x/integrations/openapi-import.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [overview](./overview.md)
- [unplugin](../helpers/unplugin.md)
