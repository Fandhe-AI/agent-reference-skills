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
| `output.banner` | `string \| ((meta: BannerMeta) => string)` | root の `output.defaultBanner` | 各生成ファイルの先頭テキスト（ライセンスヘッダーや `'use server'` など）。文字列は barrel を含む全ファイルに付く。関数はファイルごとに実行し、バナーなしなら `''` を返す |
| `output.footer` | `string \| ((meta: BannerMeta) => string)` | — | 各生成ファイルの末尾テキスト |
| `group` | `{ type: 'tag' \| 'path', name?: (context: { group: string }) => string }` | グルーピングなし | `{output.path}/{groupName}/` のサブフォルダに分割 |
| `group.type` | `'tag' \| 'path'` | — (`group` 設定時は必須) | `'tag'` は operation の最初のタグ、`'path'` は URL の最初のセグメント（`/pet/{petId}` なら `pet`）。タグなしは `default` グループ。OpenAPI 3.2 の `parent` タグは下記 Group folders |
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

各エントリは `tag` / `operationId` / `path` / `method` / `contentType` / `schemaName` を `pattern`（string または `RegExp`）で絞る。string は `new RegExp(pattern)` でコンパイルされ完全一致ではない（`'pet'` は `'petType'` / `'superpet'` にも一致。完全一致は `'^pet$'`）。`type: 'method'` は大文字・小文字どちらでも書け、Kubb は両形に対して照合する（`'GET'` / `'get'` / `/GET/` / `/get/` はいずれも GET operation に一致）。`extension` エントリは source operation の vendor extension（`x-*` キー、任意の `value` は厳密等価）で operation を選ぶ。schema には適用されない。不正な正規表現（`'('` など）は生成前に `KUBB_INVALID_PLUGIN_OPTIONS` で失敗する。`include` / `exclude` / `override` のエントリは同じ形（`type` と通常は `pattern`）で、`schemaName` 以外の type はすべて operation に一致する。`path` は `/pet/{petId}` のような完全な URL path、`contentType` は各 request body の content type、`schemaName` は `#/components/schemas` の名前に対して照合する。

優先順位: operation / schema がまず `exclude` に一致すればスキップ、次に `include` が設定されていて一致しなければスキップ、次に `override` が一致すれば plugin オプションに最初の一致をマージ、いずれでもなければ plugin オプションのまま。

`schemaName` と operation のエントリを混ぜた場合、schema は次の規則に従う:

- `schemaName` エントリのみが schema を名前で絞る
- `include` の `schemaName` エントリは、一致した schema が直接・間接に参照する schema も残す（生成する import を解決するため）。外したい schema は `exclude` に追加する
- `exclude` の `schemaName` エントリは、除外した schema からのみ参照される schema も落とす。残る schema や operation が使う schema は残る
- `override` の `schemaName` エントリは、一致した schema が参照する schema にも適用される（それ自身が `override` エントリに一致する場合を除く）
- operation エントリのみで `schemaName` エントリがない `include` は、それらの operation が直接・間接に使う schema のみ残す
- `schemaName` エントリのみの `include` は operation を生成しない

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

macro は `include` / `exclude` / `override` の照合より前に実行されるため、フィルターは書き換え後のノードを見る。下の例の `include` は、タグなしだった operation とそれらが使う schema を残す。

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
- Source: https://kubb.dev/docs/5.x/reference/plugin-options （kubb@5.40.0 の docs/5.x/reference/plugin-options.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): 操作ベースの `include` は macro の後に実行され、macro でタグを付け替えた operation の schema が残る（5.29.0, #4833）。不正な `include` / `exclude` / `override` のフィルターは `KUBB_INVALID_PLUGIN_OPTIONS` で失敗（5.29.0, #4832）。sticky な `RegExp`（`/pets/y` など）が毎回一致する（5.32.0, #4867）。`schemaName` を含むフィルターの規則・Group folders・`output.banner` の既定値の記述は docs diff 5.20 → 5.40 による（changelog に個別記録なし）。`resolver` / `defineMacro` などは `kubb/kit` から import する（`@kubb/core` の旧 export は非推奨、[deprecations](./deprecations.md)）
- Migration (5.11 → 5.20): `macroSimplifyUnion` was renamed to `macroDedupeUnion` in 5.16.0 and the old name stays as a deprecated alias until the next major (changelog v5.16.0 / v5.16.1); `macroRenameSchema` was removed from `kubb/kit` in 5.15.2 (copy its source from the macros guide); `ast.defineMacro` is deprecated in 5.18.6 in favor of `defineMacro` from `kubb/kit` (changelog v5.18.6); `output.barrel.namespace` was added in 5.15.0 (changelog v5.15.0)

### Group folders

`group` 指定時は resolver の `groupDir(group, value)` が各ファイルのフォルダーを決める（built-in members は公式 `reference/kit/resolvers`）。

| Group | Folder |
|-------|--------|
| カスタム `group.name` | `group.name` の戻り値。`type` より優先 |
| `type: 'tag'` | camelCase 化したタグ。OpenAPI 3.2 の `parent` タグのフォルダーの中（例 `animals/cats/`） |
| `type: 'path'` | 最初の path セグメント |

## Related

- [configuration](./configuration.md)
- [diagnostics](./diagnostics.md)
- [kit-api](./kit-api.md)
- [deprecations](./deprecations.md)
