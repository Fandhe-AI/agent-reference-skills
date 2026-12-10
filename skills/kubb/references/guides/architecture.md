# アーキテクチャ

Kubb converts an API spec into code through a multi-layer pipeline that separates the input spec, what is generated, the output syntax, and the output destination. Each stage can be replaced or extended (follows docs 5.x `introduction/architecture`; moved from the old `explanation/architecture`).

## レイヤー

| Layer | Responsibility |
| --- | --- |
| Adapter | Read the specification and produce an `InputNode`. |
| AST | Describe schemas and operations in a shared tree. |
| Plugin | Run templates that decide which files and declarations to emit. |
| Parser | Convert emitted nodes into source code. |
| Storage | Persist the generated files. |

## 1 つの operation からファイル生成まで

`GET /pet/{petId}`（operation ID `getPetById`、レスポンスが再利用可能な `Pet` スキーマを参照）の場合:

1. adapter が仕様を読み、参照を schema と operation に解決する
2. 共有 AST が `Pet` のフィールド・path パラメーター・レスポンスを記述する（Axios / Fetch / Zod は選ばない）
3. TypeScript プラグインがモデル型とレスポンス型を生成し、Axios プラグインがそれを import する `getPetById` クライアントを生成する。Zod プラグインは同じ入力から検証スキーマを生成できる
4. parser が各プラグインの emit したノードをソーステキストにし、Storage が出力先へ書き込む

## Config

`kubb/config` の `defineConfig` は adapter・既定の parsers・barrel プラグインを事前に配線するため、最小構成では `input` と `output` のみで済む。

```typescript
import { defineConfig } from 'kubb/config'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [],
})
```

プログラマティックなビルドやカスタムツール連携が必要な場合のみ `createKubb` を使う。

## Adapters

The adapter resolves input-specific details (references, nullability, discriminators, formats). The default OpenAPI adapter (`@kubb/adapter-oas`) reads OpenAPI 2.0 / 3.0 / 3.1 / 3.2. A custom adapter converts another input format into the same AST, so downstream plugins never read that format directly.

## AST

adapter とプラグイン間の共有モデル（[ast.md](./ast.md)）。入力を 1 度正規化するため、各プラグインは OpenAPI の参照解決を実装せずに schema と operation を扱える。`InputNode` は再利用可能な schema と operation を持ち、operation はパラメーター・リクエストボディ・レスポンスを schema ノードに結びつける。リクエストボディとレスポンスは content type ごとに 1 つの `ContentNode` を持つ。ノードは `kind` 判別子を持ち、schema は `type` 判別子も持つ。`transform` visitor がノードを書き換え、`collect` が一致ノードを集める。`ast` 名前空間は `kubb/kit` から import する。

## Plugins and Templates

Each plugin owns one kind of output, such as types, a client, or its own files. `defineExtension({ kind: 'plugin' })` returns the factory you call in `kubb.config.ts`, and its `setup` runs once to register templates, resolvers, and macros ([concepts-plugins.md](./concepts-plugins.md)).

A template converts one kind of AST node into files. `render` is called once per schema node when `kind` is `Schema`, once per operation node when `Operation`, and once per plugin when `Operations` (with an `OperationsNode` holding all operations that passed the filters). `render` returns JSX for the renderer or a `FileNode`. The old Generator (`defineGenerator`) is deprecated and remains in [generators.md](./generators.md).

Macros rewrite AST nodes before a template uses them ([macros.md](./macros.md)). They run per plugin, so one plugin's transformation does not change another plugin's input. A Printer turns a schema node into code for one target (a TypeScript type or a Zod expression) ([printers.md](./printers.md)). Resolvers decide identifiers, file names, and paths, keeping names and paths consistent across all generated files ([resolvers.md](./resolvers.md)). Clients read the type plugin's resolver, so customizing names does not break imports.

The Renderer converts the elements a template returns into a `FileNode`. Kit uses the `jsxRenderer` from `kubb/jsx` (renders JSX without React) unless you pass another one with `addTemplate(template, { renderer })` ([renderers.md](./renderers.md)).

### Lifecycle

1. The adapter parses the spec
2. Each plugin's `setup` and `kubb:plugin:setup` run once each, in plugin order
3. Kubb walks the AST once (schemas first). Each node passes through macros and the `include` / `exclude` / `override` filters and is handed to all plugins
4. Each plugin's `operations` handler runs, and `kubb:plugin:end` fires
5. After `kubb:plugins:end`, Kubb writes all files through the parser and storage
6. If configured, format, lint, and `postGenerate` run

### Dependencies and ordering

Before setup, Kubb orders the plugins: it sorts by `enforce` (`pre`, normal, `post`), then repeatedly places the first plugin whose dependencies are already placed. If none is found, it fails on a dependency cycle. Dependencies take precedence over `enforce`, and ties keep the order in `plugins`. With `plugins: [pluginAxios(), pluginTs()]`, `plugin-ts` comes first because `plugin-axios` depends on it. `defineConfig` adds `plugin-barrel` with `enforce: 'post'`, so it runs last and sees all files the others emitted.

### Choose an extension

If an existing plugin produces the output you need, use it. Otherwise build one with `kubb/kit`, which ships with `kubb`.

| Extension | Example | Start with |
| --- | --- | --- |
| Adapter | Read a format other than OpenAPI | [adapters](../kit/adapters.md) |
| Plugin | Generate a new kind of file | [creating-plugins.md](./creating-plugins.md) |
| Macro | Treat every `integer` as a `string` in one plugin | [macros.md](./macros.md) |
| Printer | Print `date` schemas as the TypeScript `Date` type | [printers.md](./printers.md) |
| Resolver | Move model files into a folder | [resolver-customization.md](./resolver-customization.md) |
| Parser | Emit a new file type | [parsers](../kit/parsers.md) |
| Storage | Write to a remote store | [storage](../kit/storage.md) |

To change the input format, use an Adapter. To add a new output, use a Plugin with a template. To change an existing output, use a Macro for schema semantics, a Printer for the code of each schema type, a Resolver for file names and paths, a Parser for file syntax, and a Storage for the output destination.

## Parsers

Each parser has the extensions it handles. Kubb selects one according to the emitted file, prints nodes during generation, and assembles the final source with `parse`. If there is no `parsers` option, `defineConfig` adds `parserTs` (`.ts` / `.js`), `parserTsx` (`.tsx` / `.jsx`), and `parserMd` (`.md` / `.markdown`). The TypeScript parser prints the banner, imports, and each source node of a `FileNode` into the file text.

プラグイン・printer・parser はそれぞれ固有の責務を持つ。プラグインが emit するファイルと宣言を選び、printer が個々の schema の出力方法を選び、parser がファイルのソーステキストを組み立てる。

## Storage

生成を出力先から分離するため、同じビルドを CLI ではディスク、テストではメモリで実行できる。

- `fsStorage()` — ディスクへ書き込む（既定）
- `memoryStorage()` — `Map` に保持。テストに最適
- カスタム `Storage` — Storage interface を実装して任意のバックエンドを対象にできる

## Notes

- 各レイヤーの詳細は個別ページを参照（Adapter は [adapter-oas.md](../adapters/adapter-oas.md)、Parser は [parser-ts.md](../parsers/parser-ts.md) 等）
- Source: https://kubb.dev/docs/5.x/introduction/architecture (docs/5.x/introduction/architecture.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): the page moved from `explanation/architecture` to `introduction/architecture`. It now documents templates (`defineTemplate`, v5.23.5, #4741) instead of generators, adds the Lifecycle, Dependencies and ordering, and Choose an extension sections, and links macros / printers / resolvers to `how-to/customize`. The statement "the 3.2 document is not validated" no longer appears, and the Storage section adds that Kubb skips files whose content has not changed. `OperationsNode` was added in v5.24.0 (#4748).
- Migration (5.11 → 5.20): the default parsers now claim `.js` / `.jsx` / `.markdown` in addition to `.ts` / `.tsx` / `.md`, and the OpenAPI adapter reads OpenAPI 3.2 without validating it (docs diff 5.11 → 5.20)
- 旧版にあった「Integrations and AI」節（`unplugin-kubb` / `kubb mcp`）は 5.x の architecture ページに無い。[unplugin.md](../helpers/unplugin.md) と [cli.md](../helpers/cli.md) を参照

## Related

- [concepts-plugins](./concepts-plugins.md)
- [generators](./generators.md)
- [resolvers](./resolvers.md)
- [renderers](./renderers.md)
- [ast](./ast.md)
- [macros](./macros.md)
- [customize](./customize.md)
- [kit/templates](../kit/templates.md)
