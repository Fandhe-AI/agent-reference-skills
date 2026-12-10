# Configure generation (recipes)

Kubb をインストール済みで OpenAPI 仕様があるプロジェクトで使う設定例。`./petStore.yaml` を自分の仕様パスに置き換え、スタックに必要なパッケージを入れて `npx kubb generate` を実行する。各 Plugin ページは単一 Plugin の設定を示し、以下は複数 Plugin を組み合わせたスタック。

The official page shows each stack in two tabs, `kubb` and `npm`. The `kubb` tab uses `kubb add`, which installs each plugin at the version pinned by the extension registry and also installs the runtime libraries the plugin lists (such as `axios`). The rest keep the `npm install` line. A `kubb.config.ts` is required, so run `npx kubb init` first if there is none.

## Pick a stack

### React Query

Types、Axios client、React 向け TanStack Query hooks。

```shell
npx kubb add plugin-ts
npx kubb add plugin-axios
npx kubb add plugin-react-query
npm install axios react @tanstack/react-query
```

```shell
npm install -D kubb typescript @kubb/plugin-ts @kubb/plugin-axios @kubb/plugin-react-query
npm install axios react @tanstack/react-query
```

```typescript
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

### Vue Query

Types、Axios client、Vue 向け TanStack Query composables。

```shell
npx kubb add plugin-ts
npx kubb add plugin-axios
npx kubb add plugin-vue-query
npm install axios vue @tanstack/vue-query
```

```shell
npm install -D kubb typescript @kubb/plugin-ts @kubb/plugin-axios @kubb/plugin-vue-query
npm install axios vue @tanstack/vue-query
```

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginAxios } from '@kubb/plugin-axios'
import { pluginVueQuery } from '@kubb/plugin-vue-query'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: true },
  plugins: [pluginTs(), pluginAxios(), pluginVueQuery({ hooks: true })],
})
```

### Zod and MSW

Zod による runtime validation と、Faker.js のモックデータを使う MSW request handlers。

```shell
npx kubb add plugin-ts
npx kubb add plugin-zod
npx kubb add plugin-faker
npx kubb add plugin-msw
npm install zod msw @faker-js/faker
```

```shell
npm install -D kubb typescript @kubb/plugin-ts @kubb/plugin-zod @kubb/plugin-faker @kubb/plugin-msw
npm install zod msw @faker-js/faker
```

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { pluginFaker } from '@kubb/plugin-faker'
import { pluginMsw } from '@kubb/plugin-msw'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: true },
  plugins: [pluginTs(), pluginZod(), pluginFaker(), pluginMsw({ parser: 'faker', handlers: true })],
})
```

Axios の代わりにグローバル `fetch` を使う場合は、`pluginAxios` を `@kubb/plugin-fetch` の `pluginFetch` に置き換える。

## Format, lint, and run commands after generation

`format` と `lint` にツール名、または `'auto'`（インストール済みのツールを選択）を設定する。`output.postGenerate` はフォーマットと lint の後にシェルコマンドを実行する。事前にツールをインストールする（例: `npm install -D @biomejs/biome oxlint`）。

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: {
    path: './src/gen',
    clean: true,
    format: 'biome',
    lint: 'oxlint',
    postGenerate: ['npm run typecheck'],
  },
  plugins: [pluginTs()],
})
```

## Check generated code in CI

When you commit generated files, `kubb generate --check` fails the pipeline if any generated file no longer matches the spec and config. It writes nothing and lists each file that would change, with line counts. If the job exits with exit code 1, run `npx kubb generate` and commit the result. Exit code 2 means a config or generation failure, or a wrong flag in the job. Commit `kubb-lock.json` together with the generated files. The check reads it to recognize formatted output, so the job needs no formatter or linter.

Adapted (not in the official docs): third-party Actions are pinned to the commit SHA of the tag shown in the trailing comment (resolved 2026-12-10) instead of a mutable tag.

```yaml
name: Kubb check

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
          cache: npm
      - run: npm ci
      - run: npx kubb generate --check
```

```yaml
kubb-check:
  image: node:22
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
  script:
    - npm ci
    - npx kubb generate --check
```

To see which generated files changed against the base branch, publish a Studio build in the same pipeline.

## Keep generated diffs reviewable

Marking the output and the lockfile as generated makes GitHub collapse them in pull requests. Use the form of `output.path` without the leading `./`:

```text
src/gen/** linguist-generated=true
kubb-lock.json linguist-generated=true
```

For a large spec, adding `group: { type: 'tag' }` to each plugin keeps changes in one folder. To get one file per plugin, give `output.path` an extension: `pluginTs({ output: { path: 'types.ts' } })`.

## Add barrel files

A barrel is an `index.ts` that re-exports a folder. `defineConfig` registers `@kubb/plugin-barrel` automatically. The defaults are as follows (details in [barrel-files.md](./barrel-files.md)):

| Barrel | Default | Change it with |
| --- | --- | --- |
| Root, such as `src/gen/index.ts` | Off | `output.barrel` on `defineConfig` |
| Plugin folder, such as `src/gen/types/index.ts` | `{ type: 'named' }` from the plugin's default `output` | `barrel` inside the plugin's `output`, or `false` to drop it |

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen', barrel: { type: 'named' } },
  plugins: [pluginTs({ output: { path: 'types', barrel: { type: 'all', nested: true } } }), pluginZod({ output: { path: 'zod', barrel: false } })],
})
```

Passing a plugin its own `output` replaces the defaults, including the barrel. If you do not set `barrel` inside it, the plugin falls back to the root `output.barrel`. A plugin writes a barrel only in directory mode (the default when `output.path` has no file extension).

## Read the spec from a git repository

仕様が別リポジトリ（API 自身のリポジトリなど）にある場合は、`input` を git リポジトリ内のファイルに向ける。`git+<repo>#<ref>:<path>` 形式で書き、毎回同じ仕様から生成されるよう `<ref>` をタグまたはコミットに固定する。

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: 'git+https://github.com/org/api.git#v2.1.0:specs/openapi.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

Kubb は `PATH` 上の `git` と自身の git 認証情報を使うため、private リポジトリも既存の credential helper や SSH key で動く。CI ではジョブにそのリポジトリへの読み取り権限を与える。完全な形式は `reference/configuration` の `input` を参照。

## Limit what a spec may read

A spec can `$ref` other files or URLs, and by default `kubb generate` reads all of them. Restrict this with `security` in the config. When `security` is set, `$ref` reads files inside the project and public hosts, and never reads secret files such as `.env` or keys. The rules are the same locally, in CI, and on a self-hosted Kubb Studio runner.

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
  security: { read: { allow: ['../shared-schemas'] } }, // or another value from the table below
})
```

| To | Set `security` to | Effect |
| --- | --- | --- |
| Share schemas from a folder next to the project | `{ read: { allow: ['../shared-schemas'] } }` | Files in the project stay readable, since `allow` adds to the project folder. |
| Read from an internal host | `{ net: { allow: ['specs.corp.internal'] } }` | Kubb reaches a listed host on a private address too. Write `host`, `*.host` for subdomains, or `host:port`, such as `localhost:3000` for a spec on your machine. |
| Reach only the hosts you list | `{ net: { public: false, allow: ['specs.corp.internal', 'raw.githubusercontent.com'] } }` | `public: false` turns every other host off. |
| Run CI without a network | `{ net: process.env.CI ? false : {} }` | On a CI runner, Kubb reaches no host. Elsewhere the built-in rules apply. |
| Refuse a folder or a host | `{ read: { deny: ['fixtures/private/**'] }, net: { deny: ['*.example.org'] } }` | A deny wins over every allow. |
| Use the company proxy | `{ net: { proxy: true } }` | Requests go through `HTTP_PROXY` or `HTTPS_PROXY`. A host on `NO_PROXY` connects directly. |

If a run fails with `KUBB_ACCESS_REFUSED`, the message shows the file or host in question and the rule that refused it.

## Watch mode, several specifications, and scripts

- `kubb generate --watch` でローカルの仕様ファイルが変わったときに再生成する。URL や git の input は 1 回だけ生成されるため、リモートの仕様が変わったら Kubb を再実行する。`defineConfig` に関数を渡すと `watch` を読めるため、増分実行中は `clean` を off にできる（Config formats 参照）。
- `defineConfig` に配列を渡すと、複数の仕様から 1 回の実行で生成できる。各要素が独自の Plugin と出力ディレクトリを持つ。CLI 出力で区別できるよう要素ごとに `name` を設定する。
- ビルドを組み立てたり diagnostics を調べたりする場合は `createKubb`（`kubb/kit` の engine）でスクリプトから Kubb を駆動する。
- CI では生成前に `kubb validate` を実行し、不正な仕様で失敗させる。

## Notes

- 例は `./src/gen` に書き出す。`clean: true` では生成前にそのディレクトリが削除されるため、手書きファイルは別の場所に置く。
- Source: https://kubb.dev/docs/5.x/how-to/recipes (kubb@5.40.0 docs/5.x/how-to/recipes.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): the 5.40 page adds the `kubb add` tab to each stack, "Check generated code in CI" (`kubb generate --check`, v5.26.0, #4787), "Keep generated diffs reviewable", "Add barrel files" (the former `how-to/barrel-files` page), and "Limit what a spec may read" (the `security` option, v5.29.0, #4842). The `kubb-lock.json` that `--check` reads was added in v5.27.0 (#4791). Exit codes: 1 means out-of-date files, 2 means a wrong flag, argument, or environment variable or a failed config or generation (v5.33.0, #4905). The `.gitattributes`, GitHub Actions, and GitLab CI snippets above are reproduced from the official page; the official page also shows `.github/workflows/kubb-check.yml` and `.gitlab-ci.yml` as file titles.
- The 5.20 text on watch mode, several specs, and `defineConfig` with a function reading `watch` is retained above; the 5.40 table drops the `watch` function sentence.

## Related

- [barrel-files.md](./barrel-files.md)
- [customize.md](./customize.md)
