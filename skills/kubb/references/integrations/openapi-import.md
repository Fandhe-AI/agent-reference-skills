# openapi-import

[`openapi-import`](https://github.com/kubb-labs/openapi-import) lets you import a spec like a TypeScript module and get the output of every plugin in your `kubb.config.ts`, without generated files:

```ts
import { type Pet, petStatusEnum } from './petStore.openapi.yaml'
```

As a [TypeScript content mapper](https://github.com/microsoft/typescript-go/pull/4712), it lets `tsc` and your editor type-check the plugin output in place of the spec. Go to definition, hover, and rename jump between the types and the spec keys. Your bundler supplies the values at run time:

```mermaid
flowchart LR
  spec[petStore.openapi.yaml] --> mapper[openapi-import]
  spec --> plugin[unplugin-kubb]
  config[kubb.config.ts]:::core --> mapper
  config --> plugin
  mapper --> types[Types in tsc and editor]
  plugin --> values[Values at run time]
```

> [!WARNING]
> `openapi-import` is experimental. It needs TypeScript 7.1.0-beta or later with `--runExternalCode`.

::steps{level="2"}

## Signature / Usage

### Install openapi-import

Install it with Kubb and the TypeScript beta:

:::code-group{sync="package-manager"}

```shell [pnpm]
pnpm add -D kubb openapi-import typescript@beta
```

```shell [npm]
npm install -D kubb openapi-import typescript@beta
```

:::

### Register the extension

Add the content mapper to `tsconfig.json`, and name the spec `<name>.openapi.yaml`:

```json [tsconfig.json]
{
  "compilerOptions": {
    "module": "ESNext",
    "moduleResolution": "Bundler",
    "strict": true,
    "noEmit": true
  },
  "contentMappers": [{ "package": "openapi-import", "extensions": [".openapi.yaml", ".openapi.yml"] }],
  "include": ["./src/**/*"]
}
```

### Run the type check

:::code-group{sync="package-manager"}

```shell [pnpm]
pnpm tsc --noEmit --runExternalCode
```

```shell [npm]
node node_modules/typescript/bin/tsc --noEmit --runExternalCode
```

:::

With npm, a bare `tsc` runs TypeScript 6, so call the binary from `typescript`. VS Code passes `--runExternalCode` only in trusted workspaces.

::

The [`openapi-import` README](https://github.com/kubb-labs/openapi-import#what-you-can-import) lists which type each schema and operation becomes.

### Choose the plugins

Without a `kubb.config.ts`, only `@kubb/plugin-ts` runs. To set plugin options or run other plugins, add a config and install each plugin it imports:

```shell [Terminal]
pnpm add -D @kubb/plugin-ts
```

```ts [kubb.config.ts]
import { pluginTs } from '@kubb/plugin-ts'
import { defineConfig } from 'kubb/config'

export default defineConfig({
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

- Put the config next to `tsconfig.json` or in a parent folder, and add its relative path to `include`, such as `./kubb.config.ts` or `../kubb.config.ts`. The mapper reloads the config when it changes.
- With several configs, a spec uses the one whose `input` is that spec, or else the first config without an `input`.

### Load the spec at run time

TypeScript does not emit the spec as JavaScript, so values such as `petStatusEnum` need a bundler. Add `kubb()` from any [build tool](./overview.md) without a `config` option, so it reads the same `kubb.config.ts` as `tsc`:

```ts [vite.config.ts]
import kubb from 'kubb/vite'
import { defineConfig } from 'vite'

export default defineConfig({
  plugins: [kubb()],
})
```

The types and values then come from one import:

```ts [src/pets.ts]
import { type GetPetByIdPath, type GetPetByIdResponse, petStatusEnum } from '../petStore.openapi.yaml'

export async function getAvailablePet({ petId }: GetPetByIdPath): Promise<GetPetByIdResponse | undefined> {
  const response = await fetch(`https://petstore3.swagger.io/api/v3/pet/${petId}`)
  const pet: GetPetByIdResponse = await response.json()

  return pet.status === petStatusEnum.available ? pet : undefined
}
```

- A config with an `input` also writes the generated files at build time. Leave `input` out to import specs only.
- The bundler reads `kubb.config.ts` once, so restart it after a config change.

### Limits

- Code a plugin writes to a separate file, such as a bundled client runtime, is not included. Point imports like the client's `importPath` at a package.
- Files that `kubb.config.ts` imports are not watched. Restart the TypeScript server after you change them.
- A changed spec runs a full Kubb build: about 0.4 s for a 10 KB spec and 2.6 s for a 1.4 MB spec.

The [README](https://github.com/kubb-labs/openapi-import#limits) lists the editor and `$ref` limits, and [`examples/pet-store`](https://github.com/kubb-labs/openapi-import/tree/main/examples/pet-store) is a working setup.

### See also

- [Build tool integrations](./overview.md)
- [Configuration reference](../reference/configuration.md)
- [`openapi-import` on GitHub](https://github.com/kubb-labs/openapi-import), with a working pet-store example

## Notes

- Relation: this is the TypeScript-side type-check integration. For `*.openapi.yaml` imports through bundler integrations (`unplugin-kubb`, `kubb/vite`, ...) see the "Import a spec" section of [overview](./overview.md) and `helpers/unplugin.md`. The bundler covers runtime values; `openapi-import` covers types for `tsc` and the editor
- Migration (5.11 → 5.20): the `*.openapi.yaml` import via `kubb()` without a `config` option was added in 5.12.6 (unplugin-kubb, #4402), and `root` defaults to the folder of `kubb.config.ts` with a `*.openapi.yaml` import using only a config whose `input` is that spec in 5.12.7 (#4409). The `openapi-import` page itself is new in the 5.20.0 docs
- Source: https://kubb.dev/docs/5.x/integrations/openapi-import (kubb@5.40.0, docs/5.x/integrations/openapi-import.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): the official page adds the flow diagram, the sentence that only `@kubb/plugin-ts` runs without a `kubb.config.ts`, the config placement rule (next to `tsconfig.json` or in a parent folder), and the selection rule for several configs (the config whose `input` is that spec, or else the first config without an `input`); the page's steps and examples are otherwise unchanged (docs diff 5.20 → 5.40, not recorded in the changelog). The 5.20 text said a spec uses "the one whose `input` matches it" and that the mapper "finds the config like the CLI does"; both were replaced by the 5.40.0 wording. The 5.40.0 page links "Build tools" to `/docs/5.x/integrations/build-tools` (not in this category) instead of the Vite page

## Related

- [overview](./overview.md)
- [unplugin](../helpers/unplugin.md)
