# Configure generation (recipes)

## Signature / Usage

Each recipe edits the `kubb.config.ts` from [Installation](../getting-started/installation.md). Replace `./petStore.yaml` with your spec.

### Pick a stack

Start from this config and fill `plugins` from the table:

```typescript [kubb.config.ts]
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'
import { pluginReactQuery } from '@kubb/plugin-react-query'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: true },
  plugins: [pluginTs(), pluginAxios(), pluginReactQuery({ hooks: true })],
})
```

> [!WARNING]
> With `clean: true`, Kubb removes `./src/gen` before it generates, so keep your own files elsewhere.

| Stack                                                                                                                 | `plugins`                                                                                                                                                        | Runtime libraries                   |
| --------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------- |
| React: types, an Axios client, and [TanStack Query](https://tanstack.com/query) hooks                                 | `pluginTs()`, `pluginAxios()`, `pluginReactQuery({ hooks: true })`                                                                                               | `axios react @tanstack/react-query` |
| Vue: the same with composables                                                                                        | `pluginTs()`, `pluginAxios()`, `pluginVueQuery({ hooks: true })` from `@kubb/plugin-vue-query`                                                                   | `axios vue @tanstack/vue-query`     |
| [Zod](https://zod.dev) validation and [MSW](https://mswjs.io) handlers with [Faker.js](https://fakerjs.dev) mock data | `pluginTs()`, `pluginZod()`, `pluginFaker()`, `pluginMsw({ parser: 'faker', handlers: true })` from `@kubb/plugin-zod`, `@kubb/plugin-faker`, `@kubb/plugin-msw` | `zod msw @faker-js/faker`           |

Install the React stack, or the same `@kubb/plugin-*` packages for another stack. [`kubb add`](../commands/add.md) installs the [registry](https://kubb.dev/extensions)-pinned version and edits `kubb.config.ts`, so run [`npx kubb init`](../commands/init.md) first if you have no config.

```shell [kubb]
npx kubb add plugin-ts
npx kubb add plugin-axios
npx kubb add plugin-react-query
npm install axios react @tanstack/react-query
```

```shell [npm]
npm install -D kubb typescript @kubb/plugin-ts @kubb/plugin-axios @kubb/plugin-react-query
npm install axios react @tanstack/react-query
```

For the global `fetch`, replace `pluginAxios` with [`pluginFetch`](../plugins/plugin-fetch.md).

### Format, lint, and run commands after generation

`format` and `lint` take a tool name, or `'auto'` for the first one installed. Install the tools first, such as `npm install -D @biomejs/biome oxlint`. [`output.postGenerate`](../reference/configuration.md#outputpostgenerate) then runs shell commands, here a `typecheck` script such as `"typecheck": "tsc --noEmit"`.

```typescript [kubb.config.ts]
output: {
  path: './src/gen',
  format: 'biome',
  lint: 'oxlint',
  postGenerate: ['npm run typecheck'],
},
```

### Check generated code in CI

When you commit the generated files, [`kubb generate --check`](../commands/generate.md#check-mode) fails the pipeline if they no longer match the spec and config. It writes nothing and lists each file that would change. Commit [`kubb-lock.json`](../commands/generate.md#kubb-lockjson) too, since the check reads it to recognize formatted output, so the job needs no formatter or linter.

```yaml [.github/workflows/kubb-check.yml]
on:
  pull_request:
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
      - uses: actions/setup-node@a0853c24544627f65ddf259abe73b1d18a591444 # v5
        with:
          node-version: 22
      - run: npm ci
      - run: npx kubb generate --check
```

```yaml [.gitlab-ci.yml]
kubb-check:
  image: node:22
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
  script:
    - npm ci
    - npx kubb generate --check
```

Exit code 1 means the files are out of date: run `npx kubb generate` and commit the result. Code 2 means the config or the generation failed, or a flag in the job is wrong. See [Exit codes](../commands/generate.md#exit-codes). To see which generated files changed against the base branch, publish a [Studio build](https://kubb.studio/docs/builds/publish-from-ci) in the same pipeline.

### Keep generated diffs reviewable

Mark the output and lockfile as generated so GitHub collapses them in pull requests, using `output.path` without the leading `./`:

```text [.gitattributes]
src/gen/** linguist-generated=true
kubb-lock.json linguist-generated=true
```

For a large spec, add [`group: { type: 'tag' }`](../reference/plugin-options.md#group) to each plugin so a change stays in one folder. For one file per plugin, give `output.path` an extension: `pluginTs({ output: { path: 'types.ts' } })`.

### Add barrel files

A barrel is an `index.ts` that re-exports a folder. `defineConfig` registers [`@kubb/plugin-barrel`](../plugins/plugin-barrel.md), which writes no root barrel and a `{ type: 'named' }` barrel in each plugin folder by default. This config turns on the root barrel, writes `export *` barrels in every TypeScript subfolder, and leaves the Zod files out:

```typescript [kubb.config.ts]
output: { path: './src/gen', barrel: { type: 'named' } },
plugins: [
  pluginTs({ output: { path: 'types', barrel: { type: 'all', nested: true } } }),
  pluginZod({ output: { path: 'zod', barrel: false } }),
],
```

> [!IMPORTANT]
> Your own `output` on a plugin replaces its default, barrel included, so set `barrel` in it or the plugin falls back to the root `output.barrel`. A plugin writes a barrel only when its `output.path` has no file extension.

[`output.barrel`](../reference/plugin-options.md#outputbarrel) has each export style and the `nested` and `namespace` fields.

### Read the spec from a git repository

For a spec in another repository, set `input` to `git+<repo>#<ref>:<path>`. Pin `<ref>` to a tag or commit so every run uses the same spec:

```typescript [kubb.config.ts]
input: 'git+https://github.com/org/api.git#v2.1.0:specs/openapi.yaml',
```

Kubb runs `git` from the `PATH` with your credentials, so a private repository works with your credential helper or SSH key. In CI, give the job read access to it. [`input`](../reference/configuration.md#input) has the full format.

### Limit what a spec may read

A spec can `$ref` other files and URLs, and by default `kubb generate` reads all of them. Set [`security`](../reference/configuration.md#security) to one of these values. Then a `$ref` reads project files and public hosts, never a secret file such as `.env` or a key, on your machine, in CI, and on a self-hosted Studio runner.

| To                                              | Set `security` to                                                                         | Effect                                                                                                                           |
| ----------------------------------------------- | ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Share schemas from a folder next to the project | `{ read: { allow: ['../shared-schemas'] } }`                                              | Project files stay readable, since `allow` adds to the project folder.                                                           |
| Read from an internal host                      | `{ net: { allow: ['specs.corp.internal'] } }`                                             | Reaches a listed host on a private address too. Write `host`, `*.host` for subdomains, or `host:port`, such as `localhost:3000`. |
| Reach only the hosts you list                   | `{ net: { public: false, allow: ['specs.corp.internal', 'raw.githubusercontent.com'] } }` | `public: false` turns every other host off.                                                                                      |
| Run CI without a network                        | `{ net: process.env.CI ? false : {} }`                                                    | No host on a CI runner. Elsewhere the built-in rules apply.                                                                      |
| Refuse a folder or a host                       | `{ read: { deny: ['fixtures/private/**'] }, net: { deny: ['*.example.org'] } }`           | A deny wins over every allow.                                                                                                    |
| Use the company proxy                           | `{ net: { proxy: true } }`                                                                | Requests go through `HTTP_PROXY` or `HTTPS_PROXY`. A host on `NO_PROXY` connects directly.                                       |

A refused read fails with [`KUBB_ACCESS_REFUSED`](../reference/diagnostics.md#kubb_access_refused), naming the file or host and the rule. [Security](../reference/security.md) lists every setting.

### Watch mode, several specifications, and scripts

| To                                         | Do this                                                                                                                                             |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| Generate again when the local spec changes | Run `kubb generate --watch`. A URL or git input generates once. See [Watch mode details](../commands/generate.md#signals). |
| Generate from several specs in one run     | Pass an array to `defineConfig`, each entry with its own plugins and output directory. A `name` per entry tells them apart in the CLI output.       |
| Drive Kubb from a script                   | Call [`createKubb`](../kit/engine.md#createkubb) to run builds or read diagnostics.                                                   |
| Fail CI on an invalid spec                 | Run [`kubb validate`](../commands/validate.md) before `kubb generate`.                                                                |

## Notes

- Migration (5.20 → 5.40): the 5.40 page adds the `kubb add` tab to each stack, "Check generated code in CI" (`kubb generate --check`, v5.26.0, #4787), "Keep generated diffs reviewable", "Add barrel files" (the former `how-to/barrel-files` page), and "Limit what a spec may read" (the `security` option, v5.29.0, #4842). The `kubb-lock.json` that `--check` reads was added in v5.27.0 (#4791). Exit codes: 1 means out-of-date files, 2 means a wrong flag, argument, or environment variable or a failed config or generation (v5.33.0, #4905). The `.gitattributes`, GitHub Actions, and GitLab CI snippets above are reproduced from the official page; the official page also shows `.github/workflows/kubb-check.yml` and `.gitlab-ci.yml` as file titles.
- Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.
- Source: https://kubb.dev/docs/5.x/how-to/recipes (`docs/5.x/how-to/recipes.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [barrel-files.md](./barrel-files.md)
- [customize.md](./customize.md)
