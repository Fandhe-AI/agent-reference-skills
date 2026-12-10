# Kit API (`kubb/kit`)

プラグイン・adapter・parser・storage を書くためのツールキット（Kubb 5.40.0 / docs 5.x reference/kit）。`kubb` パッケージに含まれ、`kubb/kit` サブパスから追加インストール不要で利用可能。`@kubb/kit` を直接依存に入れず `kubb` をインストールして `kubb/kit` から import する。`createKubb` は `kubb`、`jsxRenderer` は `kubb/jsx`、それ以外はすべて `kubb/kit` から import する。

adapter が spec を AST に読み、テンプレートが AST をファイルにし、resolver がそれらを命名する。parser がファイルを出力し、storage が書き込む（公式ページの図: Spec → Adapter → AST → Templates → Renderer / FileNode → Parser → Storage、Resolver が Templates に名前とパスを供給）。

## インポート

Adapted (not in the official docs): 下の import は本ページの表のエントリポイントを並べたもので、公式ページに同じ 1 行はない（`defineGenerator` は非推奨のため `defineTemplate` に替えた）。

```typescript
import { ast, defineExtension, defineTemplate, createResolver, createRenderer, createStorage, fsStorage, memoryStorage, Diagnostics } from 'kubb/kit'
```

## コア概念

| コンポーネント | エントリポイント | 役割 | 詳細ページ |
|-----------|------------|------|-----------|
| Plugins | `defineExtension` (`kind: 'plugin'`), `addTemplate`, `setResolver` | 主要な拡張ポイント。ファイル命名、出力フォルダ、ライフサイクルフックを所有する | [plugins.md](../kit/plugins.md) |
| Templates | `defineTemplate` | ノード種別（`'Schema'` / `'Operation'` / `'Operations'`）ごとにファイルを出力する。プラグインの `setup` で `addTemplate` する。旧 `defineGenerator` は非推奨 | 公式 `reference/kit/templates`（本スキルの `kit/` では [generators.md](../kit/generators.md) が旧 API） |
| Resolvers | `createResolver`, `Resolver` | ファイル名と出力パスを決定する。他のプラグインが名前で参照する | [resolvers.md](../kit/resolvers.md) |
| Renderers | `createRenderer`, `jsxRenderer` | テンプレートが返す要素を `FileNode` に変換する。kit は既定で `jsxRenderer` で JSX を描画する | [jsx.md](./jsx.md) |
| Adapters | `defineExtension` (`kind: 'adapter'`) | 入力仕様を、全プラグインが読み取る universal AST に変換する | [adapters.md](../kit/adapters.md) |
| Parsers | `defineExtension` (`kind: 'parser'`) | `FileNode` をディスクに書き込むソース文字列に変換する | [parsers.md](../kit/parsers.md) |
| Extensions | `defineExtension`, `meta`, `dependencies` | プラグイン・adapter・parser が共有するもの: `kind`、識別情報、互換性範囲、プラグイン依存 | [extensions.md](../kit/extensions.md) |
| Storage | `createStorage`, `fsStorage`, `memoryStorage` | 生成ファイルの格納先を決定する | [storage.md](../kit/storage.md) |

## その他の要素

| 要素 | エントリポイント | 役割 | 詳細ページ |
|------|------------|------|-----------|
| AST and node builders | `ast` | `factory` ビルダー・visitor・guard・macro・printer の名前空間 | [ast.md](../kit/ast.md) |
| Text / Casing | `text`, `casing` | 任意の出力言語向けの文字列ヘルパー（`text.quote` / `text.indent` / `text.dedent` / `text.unquote`）と識別子・ファイル名の casing（`casing.camel` / `casing.pascal` / `casing.snake` / `casing.screamingSnake` / `casing.capitalize`） | 下記 Notes |
| Engine | `createKubb`, `Diagnostics` | プラグインを実行する `kubb` パッケージの表面と、収集されるエラー | [engine.md](../kit/engine.md) |
| Unique names | `createRenamer` | 衝突しない名前を払い出す（取られた名前に 2, 3 … を足す、例 `Options2`）。1 ファイル・スコープが複数ソースから名前を宣言するときに使う | 下記 Notes |
| Lifecycle hooks | `KubbHooks`, `Hookable` | ビルドが発火する全 `kubb:*` フックとペイロード・発火タイミング | [hooks.md](../kit/hooks.md) |
| Context | `withContext`, `useKubb`, composables | フック内で使う composable | 公式 `reference/kit/context`（本スキルの `kit/` に対応ページなし） |
| Extension manifest | `kubb-extension.json` | レジストリ・`kubb add`・Studio 向けに拡張パッケージが同梱するファイル | [manifest.md](../kit/manifest.md) |
| Extension docs | `docs/` | 拡張が kubb.dev 向けに同梱する Markdown ページ | [extension-docs.md](../kit/extension-docs.md) |

## Usage

```tsx
import { addTemplate, defineExtension, defineTemplate } from 'kubb/kit'
import { File } from '@kubb/renderer-jsx'

export const zodSchema = defineTemplate({
  kind: 'Schema',
  render(node, ctx) {
    if (!node.name) return null
    return <File {...ctx.file(node)}>…</File>
  },
})

export const pluginZod = defineExtension({
  kind: 'plugin',
  meta: { name: 'plugin-zod' },
  setup(options) {
    addTemplate(zodSchema)
    return options
  },
})
```

## Notes

- Source: https://kubb.dev/docs/5.x/reference/kit （kubb@5.40.0 の docs/5.x/reference/kit.md、取得日 2026-12-10）
- Snippet taken from https://kubb.dev/docs/5.x/reference/kit/templates (kubb@5.40.0, docs/5.x/reference/kit/templates.md, retrieved 2026-12-10): the Usage example above. The 5.20 example of this page used `defineGenerator` / `addGenerator`, which are now deprecated
- Migration (5.20 → 5.40): `defineTemplate` / `addTemplate` replace `defineGenerator` / `addGenerator` and the `Generator` type (5.23.5, #4741). JSX is rendered with `jsxRenderer` when no `renderer` is set (5.23.5, #4736). Resolvers, generators and macros moved from `@kubb/core` to `@kubb/kit`; the old `@kubb/core` exports throw `KUBB_MOVED_TO_KIT` (5.23.2, #4698). `driver.inputNode` is deprecated in favor of `driver.input` and `runHook` in favor of `runCommand` (5.29.0, #4833, #4837). The kit page now also lists `createRenamer` (unique names), the Context page (`withContext`, `useKubb`) and `Hookable`; these entries come from the docs diff 5.20 → 5.40 and `createRenamer` is exported in `@kubb/kit` 5.40.0 (`dist/index.d.ts`). All deprecated v5 APIs: [deprecations](./deprecations.md)
- Migration (5.11 → 5.20): `casing` and `text` were added to `kubb/kit` in v5.18.6 (#4583), and `camelCase` / `pascalCase` from `kubb/kit` are deprecated in favor of `casing.camel` / `casing.pascal`. `kubb/kit/testing` was removed in v5.15.2 (#4510): copy the helpers you use from kubb-labs/plugins `configs/mocks.ts`. `macroRenameSchema` was removed from `kubb/kit` and `macroSimplifyUnion` was renamed `macroDedupeUnion` (v5.15.2, v5.16.0). `extractRefName`, `syncSchemaRef`, `isStringType` and `containsCircularRef` from `kubb/kit` are deprecated (v5.18.6).
- `defineExtension`（`kind` は `'plugin'` / `'adapter'` / `'parser'`）が推奨。`definePlugin` / `defineParser` / `createAdapter` は動作するが非推奨（`@kubb/kit` README）
- 組み込み macro プリセット: `macroDedupeUnion` / `macroDiscriminatorEnum` / `macroEnumName`（`ast.macro.apply` かプラグインの `setMacros` に渡す）。独自 macro は `kubb/kit` の `defineMacro`
- スキーマ名のヘルパー: `childName` / `enumPropName`（`kubb/kit` の named export）。ref・グラフ・schema の読み取りは `ast.ref` / `ast.graph` / `ast.schema` グループ（[ast.md](../kit/ast.md)）。旧名 `extractRefName` / `syncSchemaRef` / `isStringType` / `containsCircularRef` は非推奨
- `@kubb/kit` は `@kubb/core` のビルドエンジン（plugin driver・file manager・CLI reporters）から作成用 API を分離したパッケージ
- `casing` は仕様の名前を識別子・ファイル名に変換する。`casing.capitalize` 以外はすべて `{ prefix, suffix }` を受け取る（例: `casing.camel('get pet-by id')` は `'getPetById'`）。`text` は引用符や改行を含む名前で出力が壊れないようにする（例: `text.quote("o'clock")` は `'o\'clock'`）
- `casing` の入力例: `casing.pascal('get pet-by id')` は `'GetPetById'`、`casing.snake('helloWorld')` は `'hello_world'`、`casing.screamingSnake('helloWorld')` は `'HELLO_WORLD'`、`casing.capitalize('getPetById')` は `'GetPetById'`。`text` のヘルパー: `text.quote(value)`（単一引用符で囲みエスケープ。`null` / `undefined` は `''`）、`text.indent({ text, unit })`（空でない各行を `unit`、既定は空白 2 つでインデント）、`text.dedent(text)`（共通の先頭空白と前後の空行を除く）、`text.unquote(text)`（対になった `"` / `'` / `` ` `` を 1 組外す）
- Diagnostics API の詳細（`Diagnostics.Error` 等のメンバー一覧）は [engine.md](../kit/engine.md)、エラーコード一覧は [diagnostics.md](./diagnostics.md) を参照

### Unique names

`createRenamer()` は衝突しない名前を払い出す。取られた名前に 2, 3 … を足す（例 `Options2`）。content type ごとに 1 名前など、1 ファイル・スコープが複数ソースから名前を宣言するときに使う。

| Method | What it does |
|--------|--------------|
| `reserve({ name })` | `name` が割り当てられないようにする（コードが使うグローバルなど） |
| `bind({ name, owner })` | `name` をそのまま `owner` に与える（ファイルが既に import している名前など） |
| `assign({ name, owner?, emits? })` | `name` から始めて最初に空いている名前を返す。同じ `owner` は既に持つ名前を再度取れる |

`emits` は 1 候補が確保するすべての名前を返す（enum の値とその型のように、複数を書く宣言用）。すべて空いている必要がある。

```typescript
import { createRenamer } from 'kubb/kit'

const renamer = createRenamer()
renamer.reserve({ name: 'Response' })
renamer.assign({ name: 'Response' }) // 'Response2'
renamer.assign({ name: 'Status', emits: (name) => [name, `${name}Key`] }) // claims 'Status' and 'StatusKey'
```

## Related

- [diagnostics](./diagnostics.md)
- [deprecations](./deprecations.md)
- [jsx](./jsx.md)
- [@kubb/core](../plugins/core.md)
