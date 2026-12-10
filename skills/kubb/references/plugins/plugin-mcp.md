# @kubb/plugin-mcp

OpenAPI 仕様から MCP（Model Context Protocol）サーバーを生成するプラグイン。各 operation が AI アシスタントから呼べる型付き MCP ツールになり、入出力に `@kubb/plugin-zod` のスキーマを使う（plugin-mcp 5.9.11 の docs に準拠）。

各ツールハンドラーは、クライアントプラグインが生成した operation 関数を呼ぶ。`output.path` のルートに `server.ts` / `start.ts` / `.mcp.json` を書き出し、`start.ts` が `server.ts` の `startServer()` を呼び、`.mcp.json` が stdio サーバーとして `start.ts` を起動する。

## Signature / Usage

### インストール

```bash
npm install --save-dev @kubb/plugin-mcp
npm install @modelcontextprotocol/server zod
```

`@kubb/plugin-zod`・`@kubb/plugin-ts`（`pluginZod({ inferred: 'codec' })` なら任意）・クライアントプラグイン（`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client`）をあわせて登録し、クライアント側で `sdk` を未設定にする。サーバーを動かすアプリに `@modelcontextprotocol/server` v2 と `zod` 4.2 以降の v4 を入れる（`@kubb/plugin-axios` 使用時は `axios` も）。生成される `.mcp.json` は `npx tsx` を実行するため `tsx` などの TypeScript ランナーが必要。

### 設定例

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'
import { pluginFetch } from '@kubb/plugin-fetch'
import { pluginMcp } from '@kubb/plugin-mcp'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [
    pluginTs(),
    pluginZod(),
    pluginFetch({ baseURL: 'https://petstore.swagger.io/v2' }),
    pluginMcp({ output: { path: 'mcp', mode: 'directory' } }),
  ],
})
```

## Options / Props

`contentType` / `paramsCasing` / `generators` は削除され、`transformers.name` は `resolver` に置き換わった。`baseURL` などのトランスポート設定はクライアントプラグイン側で行う。

| オプション | 型 | デフォルト | 説明 |
|-----------|-----|----------|------|
| `output` | `Output` | `{ path: 'mcp', barrel: { type: 'named' } }` | ハンドラーの出力先（`path` / `mode` / `barrel` / `banner` / `footer`）。`path` は `'mcp'` のようなフォルダー名にする（単一ファイル出力 `mode: 'file'` や拡張子付き `path` では `server.ts` などの置き場が無い）。`group` 使用時もそれらはルートに残る |
| `group` | `Group` | None | tag / path によるフォルダー分割（`output.mode: 'directory'` 必須） |
| `client` | `'fetch' \| 'axios' \| 'ky' \| 'client'` | 自動検出 | ハンドラーが呼ぶ登録済みクライアントプラグイン。1 つだけなら自動検出、複数登録時に指定。`'ky'` は `@kubb/plugin-ky`。クライアントプラグインが 0 個、複数で `client` 未設定、`client` が未登録のプラグインを指す場合はビルドが失敗する |
| `include` | `Array<Include>` | None | 対象を絞り込む |
| `exclude` | `Array<Exclude>` | `[]` | 対象を除外する |
| `override` | `Array<Override>` | `[]` | パターン単位のオプション上書き |
| `resolver` | `ResolverInput<ResolverMcp>` | `resolverMcp` | 生成名・ファイルパスのカスタマイズ（`handler.name` / `tool.name` など。旧 `transformers.name`）。1 つの patch または patch の配列（左から右へ `resolverMcp` に merge） |
| `macros` | `Array<Macro>` | `[]` | 出力前の AST ノード書き換え |

## Notes

- 各ハンドラーは grouped `{ path, query, headers, body }` を渡す。常に `throwOnError: true` を渡すため、クライアントの `throwOnErrorDefault` に関わらず非 2xx は throw されツールエラーになる
- ハンドラーはクライアントの `returnType` に従う。`'full'`（既定）または `@kubb/plugin-client` の通常結果では `res.data` から成功ボディを読み、`'data'` では解決結果をツールレスポンスボディとして使う
- Migration (v4 → v5): ハンドラーは grouped `*Options` と MCP の `ServerContext` を受け取り、生成クライアント operation に委譲して `res.data` を読む。`paramsCasing` は削除
- `.mcp.json` の `args` パスは Kubb の `root` からの `start.ts` の相対パス。MCP クライアントが別フォルダーで起動する場合は絶対パスにするか、`startServer()` 前にセットアップするため独自エントリを指す。生成された `.mcp.json` のサーバーエントリは、MCP クライアントが読む `.mcp.json`（Claude Code ならプロジェクトルート）へコピーする
- MCP クライアントは JSON を送りファイルを送れないため、binary request body を持つ operation は `exclude` で除外する
- tool 一覧では `int64` フィールドは integer、binary フィールドは型なしの値として表示される（`bigint` と `Blob` に JSON Schema の形が無いため）。`text/event-stream` や JSON Lines のようにレスポンスをストリームする operation には tool が生成されない（tool は 1 つの JSON 結果を返すため）
- Migration (5.5.1 → 5.9.11): 5.6.0 で `mcpGenerator` / `serverGenerator` を廃止し `mcpOperation` / `serverOperations` template を `addTemplate` で登録（出力は同じ）。5.6.2 で OpenAPI 文書の文字列をエスケープしコンパイルできなかった実仕様の生成コードを修正。tool 名は MCP クライアントが受け付ける名前になる。クライアントプラグインが除外した operation は `server.ts` に登録されない（5.13.3）。成功しても本文の無いレスポンス（204 など）は `undefined` ではなく空のテキスト content を返す。`@kubb/plugin-ky` が加わり `client: 'ky'` を指定できる。`importPath` を持つクライアントも使える。`kubb add` / `kubb init` / `kubb update` は生成コードが import する `zod` を package.json に追加する。Kubb `^5.27.1` が必要（`@kubb/plugin-mcp` CHANGELOG.md）
- Source: https://kubb.dev/extensions/kubb-labs/plugin-mcp/options と https://kubb.dev/extensions/kubb-labs/plugin-mcp/overview （`@kubb/plugin-mcp@5.9.11`、`kubb-labs/plugins` タグ `@kubb/plugin-mcp@5.9.11`（commit `6ad1803`）の `packages/plugin-mcp/docs/{overview,options,guides/server}.md` と `.d.ts`、取得日 2026-12-10）
- 詳細は [mcp-server](../plugin-guides/mcp-server.md) を参照

## Related

- [@kubb/plugin-zod](./plugin-zod.md)
- [@kubb/plugin-fetch](./plugin-fetch.md)
- [@kubb/plugin-axios](./plugin-axios.md)
