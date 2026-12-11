# Shared plugin options

全 generator plugin が受け付ける共通オプション（`output` / `group` / `include` / `exclude` / `override` / `resolver` / `macros`）。

## Signature / Usage

```typescript
import { pluginTs } from '@kubb/plugin-ts'

pluginTs({
  output: {
    path: 'models',
    barrel: { type: 'named' },
    banner: '/* eslint-disable */',
  },
})
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `output` | `Output` | plugin ごとに設定（例: `@kubb/plugin-ts` は `{ path: 'types', barrel: { type: 'named' } }`） | ファイルの出力先とエクスポート方法。渡した `output` は plugin 既定を丸ごと置換 |
| `output.path` | `string` | plugin ごと | 出力フォルダ（global の `output.path` 基準）。`output` 設定時は必須。単一ファイルは拡張子付き名（`'types.ts'`） |
| `output.mode` | `'directory' \| 'file'` | `output.path` に拡張子があれば `'file'`、なければ `'directory'` | ファイルへの集約方法 |
| `output.barrel` | `{ type: 'all' \| 'named', nested?: boolean, namespace?: boolean } \| false` | plugin 既定の `{ type: 'named' }`、`barrel` なしで独自 `output` を渡すと `false` | `index.ts` の re-export 方式 |
| `output.banner` | `string \| ((meta: BannerMeta) => string)` | root `output.defaultBanner` | Text at the top of each generated file (such as a license header or `'use server'`). A string is added to all files, including barrels. A function runs per file; return `''` for no banner |
| `output.footer` | `string \| ((meta: BannerMeta) => string)` | — | 各生成ファイルの末尾テキスト |
| `group` | `{ type: 'tag' \| 'path', name?: (context: { group: string }) => string }` | グルーピングなし | `{output.path}/{groupName}/` のサブフォルダに分割 |
| `group.type` | `'tag' \| 'path'` | — (required when `group` is set) | `'tag'` is the operation's first tag; `'path'` is the first URL segment (`pet` for `/pet/{petId}`). Operations without a tag go in the `default` group. For the OpenAPI 3.2 `parent` tag, see Group folders below |
| `group.name` | `(context: { group: string }) => string` | `'tag'` は camelCase 化（`pet store` → `petStore`）、`'path'` は生のセグメント | グループキーをサブフォルダ名（と集約ファイルの接尾辞）に変換。指定すれば常に優先 |
| `include` | `Array<Include>` | 全て生成 | 少なくとも 1 件に一致する operation / schema のみ生成 |
| `exclude` | `Array<Exclude>` | `[]` | 一致するものをスキップ。`include` と両方一致なら `exclude` 優先 |
| `override` | `Array<Override>` | `[]` | 一致した operation に別のオプションを適用 |
| `resolver` | `ResolverPatch<Resolver>` | — | ファイル名・シンボル名の決定を上書き。省略メンバーは plugin 既定を維持 |
| `macros` | `Array<Macro>` | `[]` | 出力前に AST ノードを書き換える |

### output.mode

- `'directory'`: operation / schema ごとに 1 ファイルを `output.path` 配下に書く。`group` でサブフォルダに分割可
- `'file'`: 全てを単一ファイルに書く。`output.path` に拡張子が必要
- `'directory'` を明示するのは推論を上書きしたい場合のみ（例: `'clients.v2'` のようにドットを含むディレクトリ名）

### output.barrel

- `'named'`: シンボルを名前で re-export（明示的 import・tree-shaking 向け）
- `'all'`: `export *`
- `false`: この plugin の barrel 生成をスキップし、root barrel からも除外
- `nested: true`（例 `{ type: 'named', nested: true }`）: 各サブディレクトリに直下のみ re-export する `index.ts` を書く。`defineConfig` の root `output.barrel` に `nested` はない
- `namespace: true`: 直下の各 group を名前付き namespace として、個別の export に加えて公開する（nested barrel を有効にする）。tag で group 化した fetch client は `group.name` で `PetService` のような名前を作り、client barrel から `import { PetService }` できる。query hooks / options を生成するときは fetch の `sdk` を未設定にする。詳細は `@kubb/plugin-barrel` の options ページ（`plugin-barrel.md`）
- 解決順: plugin の `output.barrel` → `config.output.barrel` → `false`

```typescript
pluginZod({ output: { path: 'zod', barrel: { type: 'all', nested: true } } })
```

### output.banner

関数は document 情報（`title` / `description` / `version` / `baseURL`）と per-file の文脈（`filePath` / `baseName` / `isBarrel` / `isAggregation`）を受け取る。

```typescript
pluginFetch({
  output: {
    path: 'clients',
    banner: (meta) => (meta.isBarrel || meta.isAggregation ? '' : "'use server'"),
  },
})
```

`banner: '/* eslint-disable */'` と `footer: '/* eslint-enable */'` の組で lint disable を生成ファイルに限定できる。

### group

tag の group 化は `output.barrel.namespace` と組み合わせると、各 group を名前付き service として公開しつつ個別の operation import も残せる。

```typescript
pluginTs({ group: { type: 'tag' } }) // src/gen/types/pet/, src/gen/types/store/, ...
```

```typescript
pluginTs({
  group: {
    type: 'tag',
    name: ({ group }) => `${group}Api`, // src/gen/types/petApi/
  },
})
```

### include / exclude

Each entry narrows by `tag` / `operationId` / `path` / `method` / `contentType` / `schemaName` with a `pattern` (string or `RegExp`). A string is compiled with `new RegExp(pattern)` and is not an exact match (`'pet'` also matches `'petType'` / `'superpet'`; use `'^pet$'` for an exact match). `type: 'method'` can be written in either case, and Kubb matches against both forms (`'GET'` / `'get'` / `/GET/` / `/get/` all match a GET operation). An `extension` entry selects operations by a vendor extension of the source operation (an `x-*` key, with an optional `value` compared by strict equality). It does not apply to schemas. An invalid regular expression (such as `'('`) fails before generation with `KUBB_INVALID_PLUGIN_OPTIONS`. `include` / `exclude` / `override` entries have the same shape (`type` and usually `pattern`), and every type except `schemaName` matches operations. `path` is matched against the full URL path such as `/pet/{petId}`, `contentType` against each request body's content type, and `schemaName` against names under `#/components/schemas`.

Precedence: if an operation / schema first matches `exclude`, it is skipped; next, if `include` is set and it does not match, it is skipped; next, if `override` matches, the first match is merged into the plugin options; otherwise the plugin options are used as is.

When `schemaName` entries and operation entries are mixed, schemas follow these rules:

- Only `schemaName` entries filter schemas by name
- A `schemaName` entry in `include` also keeps the schemas that the matched schema references directly or indirectly (to resolve the generated imports). Add schemas you want removed to `exclude`
- A `schemaName` entry in `exclude` also drops schemas referenced only from the excluded schema. Schemas still used by remaining schemas or operations are kept
- A `schemaName` entry in `override` also applies to the schemas the matched schema references (unless a schema itself matches an `override` entry)
- An `include` with only operation entries and no `schemaName` entries keeps only the schemas those operations use directly or indirectly
- An `include` with only `schemaName` entries generates no operations

```typescript
export type Include =
  | {
      type: 'tag' | 'operationId' | 'path' | 'contentType' | 'schemaName'
      pattern: string | RegExp
    }
  | {
      type: 'method'
      pattern: HttpMethod | RegExp
    }
  | {
      type: 'extension'
      key: `x-${string}`
      value?: unknown
    }
```

```typescript
pluginTs({
  include: [
    { type: 'tag', pattern: 'pet' },
    { type: 'path', pattern: /^\/store/ },
  ],
})
```

```typescript
pluginTs({
  exclude: [
    { type: 'tag', pattern: 'internal' },
    { type: 'operationId', pattern: /^deprecated_/ },
    { type: 'extension', key: 'x-internal', value: true },
  ],
})
```

### override

各エントリは `include` と同じフィールドに加え、`override` 以外の任意の plugin オプションを受ける `options` を持つ（ネスト不可）。上から順に評価し、最初の一致が plugin 既定にマージされる。後続は積み重ならない。マージは浅く、`options` は解決済みの値を持つため、オブジェクト型オプションは plugin の値を丸ごと置換する。`mode` なしの `output` は plugin 自身の `output` と同様に `output.path` から決まる。`enum` など他のオブジェクトは全フィールドを指定する。

```typescript
export type Override = Include & {
  options: Omit<Partial<ResolvedOptions>, 'override'>
}
```

```typescript
pluginTs({
  override: [
    {
      type: 'tag',
      pattern: 'admin',
      options: {
        output: { path: 'admin' },
        enum: { type: 'enum', constCasing: 'camelCase', typeSuffix: 'Key', keyCasing: 'none' },
      },
    },
  ],
})
```

### resolver

全 resolver が共有するメンバー。plugin ごとに独自の名前空間が追加される（`@kubb/plugin-ts` の `param` / `response`、`@kubb/plugin-react-query` の `query` / `mutation` 等）。メソッド内の `this` は完全な resolver で、`this.default.name(name)` で組み込みのケーシングを再利用できる。

```typescript
type ResolverPatch = {
  name?(name: string): string // the identifier for a name
  file?: {
    baseName?(params: { name: string; extname: string }): string // the file name, extension included
    path?(params: { baseName: string; output: Output }): string // the full path, which skips output.path and group
  }
  imports?(options: ResolveImportsOptions): Array<ImportNode> // the imports for the $ref schemas a node uses
}
```

```typescript
pluginTs({
  resolver: {
    name(name) {
      return `${this.default.name(name)}Model` // Pet becomes petModel
    },
  },
})
```

### macros

各 macro のコールバック（`schema` / `operation` 等）はノードとコンテキストを受け取り、置換ノードか、そのままにする `undefined` を返す。macro は順に実行され後続は先行の出力を見る。client plugin（`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client`）は組み込み macro を先に、ユーザー macro を後に実行する。組み込み `macroDedupeUnion` / `macroDiscriminatorEnum` / `macroEnumName` は `kubb/kit` から export される。

Macros run before `include` / `exclude` / `override` matching, so filters see the rewritten nodes. The `include` in the example below keeps the operations that had no tag and the schemas they use.

```typescript
import { defineMacro } from 'kubb/kit'
import { pluginTs } from '@kubb/plugin-ts'

const macroUntagged = defineMacro({
  name: 'untagged',
  operation(node) {
    return node.tags?.length ? undefined : { ...node, tags: ['untagged'] }
  },
})

pluginTs({ macros: [macroUntagged], include: [{ type: 'tag', pattern: '^untagged$' }] })
```

## Notes

- `@kubb/plugin-barrel` は例外で引数を取らず、`output.barrel` で設定する。`@kubb/plugin-redoc` は `output.path` のみ受け付ける
- `output` を自前で渡すときは `barrel` も再指定する。省略すると `config.output.barrel` にフォールバックする
- `group` はディレクトリ出力が前提。`output.mode: 'file'` との併用は `KUBB_INVALID_PLUGIN_OPTIONS` でビルド停止
- client plugin（`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client`）が operation を `exclude` すると、それを土台とする plugin（`@kubb/plugin-react-query` / `@kubb/plugin-vue-query` / `@kubb/plugin-swr` / `@kubb/plugin-mcp`）も同じ operation をスキップする。`returnType` / `output` / `group` の `override` も同様に追従する
- Source: https://kubb.dev/docs/5.x/reference/plugin-options (docs/5.x/reference/plugin-options.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): Operation-based `include` runs after macros, so the schemas of operations whose tags a macro changed are kept (5.29.0, #4833). Invalid `include` / `exclude` / `override` filters fail with `KUBB_INVALID_PLUGIN_OPTIONS` (5.29.0, #4832). A sticky `RegExp` (such as `/pets/y`) now matches every time (5.32.0, #4867). The rules for filters that include `schemaName`, Group folders, and the description of the `output.banner` default come from the docs diff 5.20 → 5.40 (not recorded individually in the changelog). Import `resolver` / `defineMacro` and similar from `kubb/kit` (the old exports from `@kubb/core` are deprecated, see [deprecations](./deprecations.md))
- Migration (5.11 → 5.20): `macroSimplifyUnion` was renamed to `macroDedupeUnion` in 5.16.0 and the old name stays as a deprecated alias until the next major (changelog v5.16.0 / v5.16.1); `macroRenameSchema` was removed from `kubb/kit` in 5.15.2 (copy its source from the macros guide); `ast.defineMacro` is deprecated in 5.18.6 in favor of `defineMacro` from `kubb/kit` (changelog v5.18.6); `output.barrel.namespace` was added in 5.15.0 (changelog v5.15.0)

### Group folders

When `group` is set, the resolver's `groupDir(group, value)` decides each file's folder (the built-in members are in the official `reference/kit/resolvers`).

| Group | Folder |
|-------|--------|
| Custom `group.name` | The return value of `group.name`. Takes precedence over `type` |
| `type: 'tag'` | The tag in camelCase. Inside the folder of the OpenAPI 3.2 `parent` tag (for example `animals/cats/`) |
| `type: 'path'` | The first path segment |

## Related

- [configuration](./configuration.md)
- [diagnostics](./diagnostics.md)
- [kit-api](./kit-api.md)
- [deprecations](./deprecations.md)
