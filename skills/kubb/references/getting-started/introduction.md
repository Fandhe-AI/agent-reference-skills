# Introduction

Kubb は API 仕様から TypeScript の型・API クライアント・クエリフック・バリデーター・モックを生成するプラグインベースのコードジェネレーター（Kubb 5.40.0 / docs 5.x に準拠）。

## 概要

Kubb turns an API spec into the code your app uses to call that API: types, clients, query hooks, validators, and mocks. You pick the outputs with plugins in one `kubb.config.ts`. When the spec changes, run Kubb again and the code follows.

## 生成できるコード

| カテゴリ | 内容 |
|---------|------|
| TypeScript Types | `@kubb/plugin-ts` |
| HTTP Clients | `@kubb/plugin-axios` / `@kubb/plugin-fetch`（型付きクライアント） |
| Data Fetching Hooks | React Query / Vue Query / SWR |
| Validation | Zod（`@kubb/plugin-zod`） |
| Mock Data | Faker / MSW |
| Testing | Cypress |
| AI Integration | `@kubb/plugin-mcp` による生成 MCP サーバー |

## 対応 OpenAPI バージョン

デフォルトの OpenAPI アダプター（`adapterOas`）は OpenAPI 2.0 / 3.0 / 3.1 / 3.2 を読み込む。`kubb validate` は 3.2 のドキュメントも検査する（5.29.0, #4833）。

## システム要件

- **Node.js:** 22.22 以上

## クイックスタート

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'

export default defineConfig({
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs(), pluginZod()],
})
```

```bash
npx kubb init
npx kubb generate
```

## プラグインエコシステム

プラグインのソースは kubb-labs/plugins リポジトリに移り、各プラグインは独立したバージョンを持つ。レジストリ（`kubb add <extension>`）経由でインストールできる。

### プラグイン

| パッケージ | 用途 |
|-----------|------|
| `@kubb/plugin-ts` | TypeScript 型・インターフェース生成 |
| `@kubb/plugin-axios` | 型付き Axios クライアント生成 |
| `@kubb/plugin-fetch` | 型付き Fetch クライアント生成 |
| `@kubb/plugin-client` | ユーザーが書いたクライアントモジュールを呼ぶ型付き関数の生成 |
| `@kubb/plugin-zod` | Zod スキーマ生成 |
| `@kubb/plugin-react-query` | React Query フック生成 |
| `@kubb/plugin-vue-query` | Vue Query フック生成 |
| `@kubb/plugin-swr` | SWR フック生成 |
| `@kubb/plugin-faker` | Faker.js モックデータ生成 |
| `@kubb/plugin-msw` | MSW ハンドラー生成 |
| `@kubb/plugin-cypress` | Cypress テストユーティリティ生成 |
| `@kubb/plugin-mcp` | MCP サーバー生成 |
| `@kubb/plugin-redoc` | ReDoc ドキュメント生成 |

### ビルドツール・基盤

| パッケージ | 用途 |
|-----------|------|
| `kubb` | CLI・コアランタイム・OpenAPI アダプター・TS/TSX/Markdown パーサー同梱 |
| `@kubb/core` | 既定値を持たない素のエンジン（`createKubb` を import 可能） |
| `@kubb/mcp` | 削除済み（5.32.0）。`kubb mcp` コマンドの MCP サーバーだった |
| `unplugin-kubb` | Vite / webpack / Rollup などのバンドラー連携 |

## Notes

- Source: https://kubb.dev/docs/5.x/introduction （kubb@5.40.0 の docs/5.x/introduction.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): 5.40.0 の introduction は plugin の一覧を `/extensions/kubb-labs/<plugin>` のリンク付き表にし、"Start here" 表（Installation / Configure generation / Build tools と CI / Studio と AI assistants / Create a plugin / Configuration・commands・Kit API / Architecture / Comparison / orval・HeyAPI・openapi-typescript からの移行 / v4 からの移行）を持つ。`@kubb/mcp`（`kubb mcp`）は 5.32.0 で削除された（#4895）。このページの「プラグインエコシステム」表は 5.20.0 の記述を残している（`@kubb/plugin-client` の行などは 5.40.0 の introduction には無く、公式未確認）。
- 5.40.0 の introduction の Community 節: MIT ライセンス、質問は [Discord](https://discord.gg/shfBFeczrm)、バグは GitHub、[FAQ](/docs/5.x/community/faq) も参照
- Migration (5.11 → 5.20): the OpenAPI adapter reads OpenAPI 3.2 in addition to 2.0 / 3.0 / 3.1 and does not validate a 3.2 document yet; the changelog records 3.2 `query` operations (#4285), 3.2 streamed-response fields (#4541) and 3.0 / 3.1 / 3.2 fields previously skipped (#4561). The Node.js requirement is 22.22+ (5.13.0, #4426).
- v5 で `@kubb/plugin-solid-query` と `@kubb/plugin-svelte-query` は削除され、代替は無い（最終版は 4.39.3）
- `@kubb/plugin-oas` は `adapterOas`（`defineConfig` が既定で供給）に置き換えられた
- `@kubb/plugin-client` の役割が変わり、ユーザーが書いたクライアントモジュールを呼ぶ型付き関数のジェネレーターになった。Axios / Fetch クライアントは `@kubb/plugin-axios` / `@kubb/plugin-fetch`

## Related

- [installation.md](./installation.md)
- [quick-start.md](./quick-start.md)
