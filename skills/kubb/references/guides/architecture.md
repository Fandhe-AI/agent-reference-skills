# アーキテクチャ

Kubb は入力仕様・生成内容・出力構文・出力先を分離した多層パイプラインで API 仕様をコードへ変換する。各ステージを置き換え・拡張できる（docs 5.x `introduction/architecture` に準拠。旧 `explanation/architecture` から移動）。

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

adapter は入力固有の詳細（参照・null 許容性・discriminator・format）を解決する。既定の OpenAPI adapter（`@kubb/adapter-oas`）は OpenAPI 2.0 / 3.0 / 3.1 / 3.2 を読む。カスタム adapter は別の入力形式を同じ AST に変換するため、下流のプラグインはその形式を直接読まない。

## AST

adapter とプラグイン間の共有モデル（[ast.md](./ast.md)）。入力を 1 度正規化するため、各プラグインは OpenAPI の参照解決を実装せずに schema と operation を扱える。`InputNode` は再利用可能な schema と operation を持ち、operation はパラメーター・リクエストボディ・レスポンスを schema ノードに結びつける。リクエストボディとレスポンスは content type ごとに 1 つの `ContentNode` を持つ。ノードは `kind` 判別子を持ち、schema は `type` 判別子も持つ。`transform` visitor がノードを書き換え、`collect` が一致ノードを集める。`ast` 名前空間は `kubb/kit` から import する。

## Plugins と Templates

各プラグインは型・クライアント・自作ファイルなど 1 つの出力を所有する。`defineExtension({ kind: 'plugin' })` が `kubb.config.ts` で呼ぶ factory を返し、その `setup` が 1 度だけ実行されて template・resolver・macro を登録する（[concepts-plugins.md](./concepts-plugins.md)）。

Template は 1 種類の AST ノードをファイルへ変換する。`kind` が `Schema` なら schema ノードごとに 1 回、`Operation` なら operation ノードごとに 1 回、`Operations` ならプラグインごとに 1 回（フィルターを通った全 operation を持つ `OperationsNode` 付き）`render` が呼ばれる。`render` は renderer 向けの JSX か `FileNode` を返す。旧 Generator（`defineGenerator`）は deprecated で、[generators.md](./generators.md) に残る。

Macros は template が使う前に AST ノードを書き換える（[macros.md](./macros.md)）。プラグインごとに実行されるため、1 つのプラグインの変換が他のプラグインの入力を変えない。Printer は schema ノードを 1 つの対象のコード（TypeScript の型や Zod 式）にする（[printers.md](./printers.md)）。Resolvers は識別子・ファイル名・パスを決め、生成ファイル全体で名前とパスを一貫させる（[resolvers.md](./resolvers.md)）。クライアントは型プラグインの resolver を読むため、名前をカスタマイズしても import が壊れない。

Renderer は template が返す要素を `FileNode` に変換する。Kit は `addTemplate(template, { renderer })` で別のものを渡さない限り `kubb/jsx` の `jsxRenderer`（React なしで JSX を描画）を使う（[renderers.md](./renderers.md)）。

### Lifecycle

1. adapter が仕様を parse する
2. 各プラグインの `setup` と `kubb:plugin:setup` が、プラグイン順に 1 度ずつ実行される
3. Kubb が AST を 1 度走査する（schema が先）。各ノードは macro と `include` / `exclude` / `override` フィルターを通って全プラグインへ渡る
4. 各プラグインの `operations` ハンドラーが実行され、`kubb:plugin:end` が発火する
5. `kubb:plugins:end` の後、Kubb が parser と storage を通して全ファイルを書く
6. config に設定があれば format・lint・`postGenerate` が実行される

### Dependencies and ordering

Kubb は setup の前にプラグインを並べる: `enforce`（`pre`、通常、`post`）で整列し、次に dependency が配置済みの最初のプラグインを順に置く。見つからなければ dependency の循環で失敗する。Dependencies は `enforce` より優先され、同順位は `plugins` 内の順序を保つ。`plugins: [pluginAxios(), pluginTs()]` なら `plugin-axios` が `plugin-ts` に依存するため `plugin-ts` が先になる。`defineConfig` は `enforce: 'post'` の `plugin-barrel` を足すため、最後に実行され他が出力した全ファイルを見る。

### Choose an extension

既存のプラグインが必要な出力を生成するならそれを使う。そうでなければ `kubb` に同梱の `kubb/kit` で作る。

| Extension | Example | Start with |
| --- | --- | --- |
| Adapter | Read a format other than OpenAPI | [adapters](../kit/adapters.md) |
| Plugin | Generate a new kind of file | [creating-plugins.md](./creating-plugins.md) |
| Macro | Treat every `integer` as a `string` in one plugin | [macros.md](./macros.md) |
| Printer | Print `date` schemas as the TypeScript `Date` type | [printers.md](./printers.md) |
| Resolver | Move model files into a folder | [resolver-customization.md](./resolver-customization.md) |
| Parser | Emit a new file type | [parsers](../kit/parsers.md) |
| Storage | Write to a remote store | [storage](../kit/storage.md) |

入力形式を変えるなら Adapter、新しい出力を足すなら template 付き Plugin、既存の出力を変えるなら schema の意味は Macro・schema 型ごとのコードは Printer・ファイル名やパスは Resolver、ファイル構文は Parser、出力先は Storage。

## Parsers

各 parser は担当する拡張子を持ち、Kubb は emit されたファイルに応じて選択し、生成中にノードを出力して `parse` で最終ソースを組み立てる。`parsers` オプションが無ければ `defineConfig` が `parserTs`（`.ts` / `.js`）、`parserTsx`（`.tsx` / `.jsx`）、`parserMd`（`.md` / `.markdown`）を足す。TypeScript parser は `FileNode` の banner・imports・各 source ノードをファイルテキストに出力する。

プラグイン・printer・parser はそれぞれ固有の責務を持つ。プラグインが emit するファイルと宣言を選び、printer が個々の schema の出力方法を選び、parser がファイルのソーステキストを組み立てる。

## Storage

生成を出力先から分離するため、同じビルドを CLI ではディスク、テストではメモリで実行できる。

- `fsStorage()` — ディスクへ書き込む（既定）
- `memoryStorage()` — `Map` に保持。テストに最適
- カスタム `Storage` — Storage interface を実装して任意のバックエンドを対象にできる

## Notes

- 各レイヤーの詳細は個別ページを参照（Adapter は [adapter-oas.md](../adapters/adapter-oas.md)、Parser は [parser-ts.md](../parsers/parser-ts.md) 等）
- Source: https://kubb.dev/docs/5.x/introduction/architecture (kubb@5.40.0 の docs/5.x/introduction/architecture.md、取得日 2026-12-10)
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
