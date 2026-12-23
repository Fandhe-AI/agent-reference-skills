# Kit API (`kubb/kit`)

A toolkit for writing plugins, adapters, parsers, and storage (Kubb 5.40.0 / docs 5.x reference/kit). It is included in the `kubb` package and available from the `kubb/kit` subpath with no extra install. Do not add `@kubb/kit` as a direct dependency; install `kubb` and import from `kubb/kit`. Import `createKubb` from `kubb`, `jsxRenderer` from `kubb/jsx`, and everything else from `kubb/kit`.

An adapter reads the spec into an AST, templates turn the AST into files, and a resolver names them. A parser outputs the files and storage writes them (diagram on the official page: Spec → Adapter → AST → Templates → Renderer / FileNode → Parser → Storage, with the Resolver supplying names and paths to Templates).

## インポート

Adapted (not in the official docs): the imports below list the entry points from this page's table, and the official page has no identical single line (`defineGenerator` is deprecated, so it was replaced with `defineTemplate`).

```typescript
import { ast, defineExtension, defineTemplate, createResolver, createRenderer, createStorage, fsStorage, memoryStorage, Diagnostics } from 'kubb/kit'
```

## コア概念

| コンポーネント | エントリポイント | 役割 | 詳細ページ |
|-----------|------------|------|-----------|
| Plugins | `defineExtension` (`kind: 'plugin'`), `addTemplate`, `setResolver` | The main extension point. Owns file naming, the output folder, and lifecycle hooks | [plugins.md](../kit/plugins.md) |
| Templates | `defineTemplate` | Output files per node kind (`'Schema'` / `'Operation'` / `'Operations'`). Call `addTemplate` in the plugin's `setup`. The former `defineGenerator` is deprecated | [templates.md](../kit/templates.md) (the old API is [generators.md](../kit/generators.md)) |
| Resolvers | `createResolver`, `Resolver` | Decide file names and output paths. Other plugins refer to them by name | [resolvers.md](../kit/resolvers.md) |
| Renderers | `createRenderer`, `jsxRenderer` | Convert the elements a template returns into `FileNode`. The kit renders JSX with `jsxRenderer` by default | [jsx.md](./jsx.md) |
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
| Unique names | `createRenamer` | Hands out non-colliding names (appends 2, 3 ... to a taken name, e.g. `Options2`). Use it when one file / scope declares names from several sources | See Notes below |
| Lifecycle hooks | `KubbHooks`, `Hookable` | All `kubb:*` hooks the build fires, with their payloads and when they fire | [hooks.md](../kit/hooks.md) |
| Context | `withContext`, `useKubb`, composables | Composables used inside hooks | [context.md](../kit/context.md) |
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

- Partial update (5.40 → 5.42, retrieved 2026-12-23): only the parts named here follow kubb@5.42.0; the rest of the page is as retrieved at the version in its Source line. The `@kubb/kit` bullet was updated: CLI reporters were removed (5.41.6, #5012).
- Source: https://kubb.dev/docs/5.x/reference/kit (kubb@5.40.0, docs/5.x/reference/kit.md, retrieved 2026-12-10)
- Snippet taken from https://kubb.dev/docs/5.x/reference/kit/templates (kubb@5.40.0, docs/5.x/reference/kit/templates.md, retrieved 2026-12-10): the Usage example above. The 5.20 example of this page used `defineGenerator` / `addGenerator`, which are now deprecated
- Migration (5.20 → 5.40): `defineTemplate` / `addTemplate` replace `defineGenerator` / `addGenerator` and the `Generator` type (5.23.5, #4741). JSX is rendered with `jsxRenderer` when no `renderer` is set (5.23.5, #4736). Resolvers, generators and macros moved from `@kubb/core` to `@kubb/kit`; the old `@kubb/core` exports throw `KUBB_MOVED_TO_KIT` (5.23.2, #4698). `driver.inputNode` is deprecated in favor of `driver.input` and `runHook` in favor of `runCommand` (5.29.0, #4833, #4837). The kit page now also lists `createRenamer` (unique names), the Context page (`withContext`, `useKubb`) and `Hookable`; these entries come from the docs diff 5.20 → 5.40 and `createRenamer` is exported in `@kubb/kit` 5.40.0 (`dist/index.d.ts`). All deprecated v5 APIs: [deprecations](./deprecations.md)
- Migration (5.11 → 5.20): `casing` and `text` were added to `kubb/kit` in v5.18.6 (#4583), and `camelCase` / `pascalCase` from `kubb/kit` are deprecated in favor of `casing.camel` / `casing.pascal`. `kubb/kit/testing` was removed in v5.15.2 (#4510): copy the helpers you use from kubb-labs/plugins `configs/mocks.ts`. `macroRenameSchema` was removed from `kubb/kit` and `macroSimplifyUnion` was renamed `macroDedupeUnion` (v5.15.2, v5.16.0). `extractRefName`, `syncSchemaRef`, `isStringType` and `containsCircularRef` from `kubb/kit` are deprecated (v5.18.6).
- `defineExtension`（`kind` は `'plugin'` / `'adapter'` / `'parser'`）が推奨。`definePlugin` / `defineParser` / `createAdapter` は動作するが非推奨（`@kubb/kit` README）
- 組み込み macro プリセット: `macroDedupeUnion` / `macroDiscriminatorEnum` / `macroEnumName`（`ast.macro.apply` かプラグインの `setMacros` に渡す）。独自 macro は `kubb/kit` の `defineMacro`
- スキーマ名のヘルパー: `childName` / `enumPropName`（`kubb/kit` の named export）。ref・グラフ・schema の読み取りは `ast.ref` / `ast.graph` / `ast.schema` グループ（[ast.md](../kit/ast.md)）。旧名 `extractRefName` / `syncSchemaRef` / `isStringType` / `containsCircularRef` は非推奨
- `@kubb/kit` は `@kubb/core` のビルドエンジン（plugin driver・file manager）から作成用 API を分離したパッケージ
- `casing` は仕様の名前を識別子・ファイル名に変換する。`casing.capitalize` 以外はすべて `{ prefix, suffix }` を受け取る（例: `casing.camel('get pet-by id')` は `'getPetById'`）。`text` は引用符や改行を含む名前で出力が壊れないようにする（例: `text.quote("o'clock")` は `'o\'clock'`）
- Example inputs for `casing`: `casing.pascal('get pet-by id')` gives `'GetPetById'`, `casing.snake('helloWorld')` gives `'hello_world'`, `casing.screamingSnake('helloWorld')` gives `'HELLO_WORLD'`, and `casing.capitalize('getPetById')` gives `'GetPetById'`. The `text` helpers: `text.quote(value)` (wraps in single quotes and escapes; `null` / `undefined` give `''`), `text.indent({ text, unit })` (indents each non-empty line by `unit`, default two spaces), `text.dedent(text)` (removes the common leading whitespace and leading / trailing blank lines), `text.unquote(text)` (removes one pair of matching `"` / `'` / `` ` ``)
- Diagnostics API の詳細（`Diagnostics.Error` 等のメンバー一覧）は [engine.md](../kit/engine.md)、エラーコード一覧は [diagnostics.md](./diagnostics.md) を参照

### Unique names

`createRenamer()` hands out non-colliding names. It appends 2, 3 ... to a taken name (e.g. `Options2`). Use it when one file / scope declares names from several sources, such as one name per content type.

| Method | What it does |
|--------|--------------|
| `reserve({ name })` | Prevents `name` from being assigned (globals that the code uses, etc.) |
| `bind({ name, owner })` | Gives `name` to `owner` as is (a name the file already imports, etc.) |
| `assign({ name, owner?, emits? })` | Returns the first free name starting from `name`. The same `owner` can take a name it already holds again |

`emits` returns all the names one candidate reserves (for declarations that write several, such as an enum's values and its type). All of them must be free.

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
