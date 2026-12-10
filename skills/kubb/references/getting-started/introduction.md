# Introduction

Kubb is a plugin-based code generator that produces TypeScript types, API clients, query hooks, validators, and mocks from an API spec (follows Kubb 5.40.0 / docs 5.x).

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

The default OpenAPI adapter (`adapterOas`) loads OpenAPI 2.0 / 3.0 / 3.1 / 3.2. `kubb validate` also checks 3.2 documents (5.29.0, #4833).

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
| `@kubb/mcp` | Removed (5.32.0). It was the MCP server of the `kubb mcp` command |
| `unplugin-kubb` | Vite / webpack / Rollup などのバンドラー連携 |

## Notes

- Source: https://kubb.dev/docs/5.x/introduction (docs/5.x/introduction.md of kubb@5.40.0, retrieved 2026-12-10)
- Migration (5.20 → 5.40): The 5.40.0 introduction lists plugins in a table with links to `/extensions/kubb-labs/<plugin>`, and has a "Start here" table (Installation / Configure generation / Build tools and CI / Studio and AI assistants / Create a plugin / Configuration, commands, Kit API / Architecture / Comparison / Migration from orval, HeyAPI, and openapi-typescript / Migration from v4). `@kubb/mcp` (`kubb mcp`) was removed in 5.32.0 (#4895). The "plugin ecosystem" table on this page keeps the 5.20.0 wording (rows such as `@kubb/plugin-client` are not in the 5.40.0 introduction and are not confirmed in the official docs).
- Community section of the 5.40.0 introduction: MIT license, questions on [Discord](https://discord.gg/shfBFeczrm), bugs on GitHub, see also the [FAQ](https://kubb.dev/docs/5.x/community/faq)
- Migration (5.11 → 5.20): the OpenAPI adapter reads OpenAPI 3.2 in addition to 2.0 / 3.0 / 3.1 and does not validate a 3.2 document yet; the changelog records 3.2 `query` operations (#4285), 3.2 streamed-response fields (#4541) and 3.0 / 3.1 / 3.2 fields previously skipped (#4561). The Node.js requirement is 22.22+ (5.13.0, #4426).
- v5 で `@kubb/plugin-solid-query` と `@kubb/plugin-svelte-query` は削除され、代替は無い（最終版は 4.39.3）
- `@kubb/plugin-oas` は `adapterOas`（`defineConfig` が既定で供給）に置き換えられた
- `@kubb/plugin-client` の役割が変わり、ユーザーが書いたクライアントモジュールを呼ぶ型付き関数のジェネレーターになった。Axios / Fetch クライアントは `@kubb/plugin-axios` / `@kubb/plugin-fetch`

## Related

- [installation.md](./installation.md)
- [quick-start.md](./quick-start.md)
