---
name: mcp-sdk
description: >
  MCP 公式 SDK（TypeScript 2.6.0/Python mcp 2.4.1、MCPServer=旧 FastMCP）、v1→v2 移行。
  @modelcontextprotocol/server・client、McpServer、requireBearerAuth、OAuthClientProvider、versionNegotiation、
  registerTool/registerResource/registerPrompt、serveStdio、createMcpHandler、inputRequired/elicitInput、completable、
  TasksExtension、EventsExtension、loadSkills、ProtocolError、OpenTelemetry。Model Context Protocol の仕様は mcp-spec。
user-invocable: false
---

# MCP SDK

Model Context Protocol の公式 SDK の利用法リファレンス。収録範囲は TypeScript SDK の導入、サーバー実装と公開方法、クライアント、プロトコル版の違い、低レベル API と拡張、テストとトラブルシューティング、v1→v2 と 2026-07-28 への移行、および Python SDK の導入、テスト、版の違い、トラブルシューティング、v1→v2 移行、サーバー実装（tools / resources / prompts とハンドラー内の機能）、クライアント（接続、transport、OAuth、コールバック、購読、キャッシュ、middleware、複数サーバー）、公開と認可、低レベル API と拡張。

## 対象バージョン

| SDK | 版 | tag / commit |
| --- | --- | --- |
| TypeScript `@modelcontextprotocol/server` / `client` | 2.6.0 | `v2.6.0` = `fae78de4b96fac9a5999e8dbbaf089750e60461f` |
| Python `mcp` | 2.4.1 | `v2.4.1` = `8472c8a24364fe3015cae5948de5f58904edd708` |

v1（TypeScript の `@modelcontextprotocol/sdk`、Python の `mcp` 1.x）の API リファレンスは対象外。v2 への移行は `ts-migration`（TypeScript）と `py-get-started` の `migration-*`（Python）。v1 と v2 は import パスが異なる。

## 他スキルとの使い分け

- MCP のプロトコル仕様そのもの: `mcp-spec`
- Cloudflare の `McpAgent`: `cloudflare-agents`
- Claude Code などのホスト側の MCP 設定: 各ホストのスキル

## ディレクトリ構成

```text
mcp-sdk/
├── SKILL.md
├── LICENSE.md
├── references/
│   ├── ts-get-started/
│   │   ├── README.md
│   │   ├── overview.md
│   │   ├── first-server.md
│   │   ├── real-host.md
│   │   ├── first-client.md
│   │   └── packages.md
│   ├── ts-servers/
│   │   ├── README.md
│   │   ├── tools.md
│   │   ├── resources.md
│   │   ├── skills.md
│   │   ├── events.md
│   │   ├── events-webhooks.md
│   │   ├── prompts.md
│   │   ├── completion.md
│   │   ├── logging-progress-cancellation.md
│   │   ├── elicitation.md
│   │   ├── sampling.md
│   │   ├── input-required.md
│   │   ├── tasks.md
│   │   ├── notifications.md
│   │   └── errors.md
│   ├── ts-serving/
│   │   ├── README.md
│   │   ├── stdio.md
│   │   ├── http.md
│   │   ├── express.md
│   │   ├── hono.md
│   │   ├── fastify.md
│   │   ├── web-standard.md
│   │   ├── sessions-state-scaling.md
│   │   ├── authorization.md
│   │   └── legacy-clients.md
│   ├── ts-clients/
│   │   ├── README.md
│   │   ├── connect.md
│   │   ├── calling.md
│   │   ├── server-requests.md
│   │   ├── roots.md
│   │   ├── subscriptions.md
│   │   ├── tasks.md
│   │   ├── oauth.md
│   │   ├── machine-auth.md
│   │   ├── middleware.md
│   │   ├── caching.md
│   │   ├── skills.md
│   │   └── events.md
│   ├── ts-advanced/
│   │   ├── README.md
│   │   ├── protocol-versions.md
│   │   ├── low-level-server.md
│   │   ├── custom-methods.md
│   │   ├── extensions.md
│   │   ├── schema-libraries.md
│   │   ├── custom-transports.md
│   │   ├── wire-schemas.md
│   │   ├── gateway.md
│   │   ├── opentelemetry.md
│   │   ├── testing.md
│   │   └── troubleshooting.md
│   ├── ts-migration/
│   │   ├── README.md
│   │   ├── overview.md
│   │   ├── upgrade-to-v2-1.md
│   │   ├── upgrade-to-v2-2.md
│   │   └── support-2026-07-28.md
│   ├── py-get-started/
│   │   ├── README.md
│   │   ├── overview.md
│   │   ├── installation.md
│   │   ├── first-steps.md
│   │   ├── real-host.md
│   │   ├── testing.md
│   │   ├── whats-new.md
│   │   ├── protocol-versions.md
│   │   ├── deprecated.md
│   │   ├── fastmcp.md
│   │   ├── troubleshooting.md
│   │   ├── migration-1.md
│   │   ├── migration-2.md
│   │   └── migration-3.md
│   ├── py-servers/
│   │   ├── README.md
│   │   ├── tools.md
│   │   ├── structured-output.md
│   │   ├── resources.md
│   │   ├── uri-templates.md
│   │   ├── prompts.md
│   │   ├── completions.md
│   │   ├── media.md
│   │   └── handling-errors.md
│   ├── py-handlers/
│   │   ├── README.md
│   │   ├── context.md
│   │   ├── dependencies.md
│   │   ├── lifespan.md
│   │   ├── elicitation.md
│   │   ├── multi-round-trip.md
│   │   ├── sampling-and-roots.md
│   │   ├── progress.md
│   │   ├── cancellation.md
│   │   ├── logging.md
│   │   └── subscriptions.md
│   ├── py-run/
│   │   ├── README.md
│   │   ├── asgi.md
│   │   ├── deploy.md
│   │   ├── authorization.md
│   │   ├── legacy-clients.md
│   │   └── opentelemetry.md
│   ├── py-client/
│   │   ├── README.md
│   │   ├── overview.md
│   │   ├── transports.md
│   │   ├── oauth.md
│   │   ├── oauth-many-users.md
│   │   ├── oauth-customising.md
│   │   ├── oauth-migration.md
│   │   ├── oauth-clients.md
│   │   ├── identity-assertion.md
│   │   ├── callbacks.md
│   │   ├── subscriptions.md
│   │   ├── caching.md
│   │   ├── middleware.md
│   │   └── session-groups.md
│   └── py-advanced/
│       ├── README.md
│       ├── low-level-server.md
│       ├── middleware.md
│       ├── pagination.md
│       ├── header-parameters.md
│       ├── extensions.md
│       ├── writing-extensions.md
│       ├── extension-points.md
│       ├── apps.md
│       └── skills.md
├── samples/
│   ├── README.md
│   ├── ts-tools.md
│   ├── ts-bearer-auth.md
│   ├── ts-multi-round-trip.md
│   ├── ts-client-credentials.md
│   ├── py-tools.md
│   ├── py-multi-round-trip.md
│   └── py-bearer-auth.md
└── scripts/
    ├── README.md
    ├── install.md
    ├── codemod.md
    ├── inspector.md
    └── python-cli.md
```

## 探索手順

1. 下の表でタスクに合うカテゴリを選ぶ
2. カテゴリの `README.md` で該当ページを特定する
3. 該当ページだけを読む。長いページは見出しで該当節に絞る
4. 非推奨・experimental の有無を各ページの `## Notes` で確認する

## タスク → カテゴリ

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| TypeScript の SDK の概要、最初のサーバー / クライアント、ホスト登録、パッケージ構成 | ts-get-started | [references/ts-get-started/README.md](references/ts-get-started/README.md) |
| tools / resources / prompts / completion の公開 | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |
| ユーザー入力の要求（elicitation / sampling / input_required） | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |
| 通知、ログ、進捗、キャンセル、エラー | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |
| 拡張（skills / events / tasks）のサーバー側 | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |
| サーバーの公開方法（stdio / HTTP / Express / Hono / Fastify / web-standard）、セッションとスケール、旧クライアント対応 | ts-serving | [references/ts-serving/README.md](references/ts-serving/README.md) |
| 認可（bearer token、protected resource metadata、scope） | ts-serving | [references/ts-serving/README.md](references/ts-serving/README.md) |
| クライアントの接続と呼び出し、サーバーからの要求への応答、購読、middleware、キャッシュ | ts-clients | [references/ts-clients/README.md](references/ts-clients/README.md) |
| OAuth、ユーザー不在の認証 | ts-clients | [references/ts-clients/README.md](references/ts-clients/README.md) |
| 拡張（skills / events / tasks）のクライアント側 | ts-clients | [references/ts-clients/README.md](references/ts-clients/README.md) |
| TypeScript のプロトコル版（legacy / modern）の違いとネゴシエーション | ts-advanced | [references/ts-advanced/README.md](references/ts-advanced/README.md) |
| 低レベル `Server`、独自メソッド、拡張、スキーマライブラリ、wire schema | ts-advanced | [references/ts-advanced/README.md](references/ts-advanced/README.md) |
| 独自 transport、gateway / worker fleet、OpenTelemetry | ts-advanced | [references/ts-advanced/README.md](references/ts-advanced/README.md) |
| TypeScript のサーバーのテスト、エラー文からの逆引き | ts-advanced | [references/ts-advanced/README.md](references/ts-advanced/README.md) |
| TypeScript の v1（`@modelcontextprotocol/sdk`）から v2 への移行 | ts-migration | [references/ts-migration/README.md](references/ts-migration/README.md) |
| プロトコル 2026-07-28 への対応 | ts-migration | [references/ts-migration/README.md](references/ts-migration/README.md) |
| Python の導入、最初のサーバー、ホスト登録（`mcp install`）、PyPI 公開、テスト | py-get-started | [references/py-get-started/README.md](references/py-get-started/README.md) |
| Python の v2 の変更点、プロトコル版（`mode=`）、FastMCP との違い、非推奨機能 | py-get-started | [references/py-get-started/README.md](references/py-get-started/README.md) |
| Python のエラー文からの逆引き、v1（`mcp` 1.x / `FastMCP`）から v2 への移行 | py-get-started | [references/py-get-started/README.md](references/py-get-started/README.md) |
| Python の tools / resources / prompts / completions の公開、構造化出力、画像・音声・アイコン | py-servers | [references/py-servers/README.md](references/py-servers/README.md) |
| Python の URI テンプレートとパスの安全性、エラーの返し方 | py-servers | [references/py-servers/README.md](references/py-servers/README.md) |
| Python のハンドラーで使う `Context`、依存の注入（`Resolve`）、lifespan | py-handlers | [references/py-handlers/README.md](references/py-handlers/README.md) |
| Python のユーザー入力の要求（elicitation / 複数往復 / sampling / roots） | py-handlers | [references/py-handlers/README.md](references/py-handlers/README.md) |
| Python の進捗、キャンセル、ログ、変更通知の購読 | py-handlers | [references/py-handlers/README.md](references/py-handlers/README.md) |
| Python のサーバーを既存の ASGI アプリに組み込む、本番公開（Host の許可リスト、複数ワーカー）、旧クライアント対応、OpenTelemetry | py-run | [references/py-run/README.md](references/py-run/README.md) |
| Python のサーバーの認可（`TokenVerifier`、`AuthSettings`、scope） | py-run | [references/py-run/README.md](references/py-run/README.md) |
| Python のクライアントの接続と呼び出し、transport、コールバック、購読、キャッシュ、middleware、複数サーバー | py-client | [references/py-client/README.md](references/py-client/README.md) |
| Python のクライアントの OAuth（`BrowserAuth`、`OAuthApp`、`OAuthClientProvider` からの移行、ID-JAG） | py-client | [references/py-client/README.md](references/py-client/README.md) |
| Python の低レベル `Server`、middleware、ページング、ヘッダー引数 | py-advanced | [references/py-advanced/README.md](references/py-advanced/README.md) |
| Python の拡張（利用、自作、MCP Apps、Agent Skills） | py-advanced | [references/py-advanced/README.md](references/py-advanced/README.md) |
| 動く実例（tools、bearer 認証、複数往復、client credentials） | samples | [samples/README.md](samples/README.md) |
| インストール、codemod、Inspector、`mcp` コマンド | scripts | [scripts/README.md](scripts/README.md) |

## 出典・ライセンス・改変

- 出典: [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.6.0/docs) の `docs/`（`skills` ページは `skills/mcp-typescript-sdk-skills/references/` の `server.md` と `client.md`、`upgrade-to-v2-*` は `skills/mcp-typescript-sdk-upgrade-to-v2/` も使用）、`examples/`（`samples/ts-*`）、`packages/codemod/` と `README.md`（`scripts/`）
- 出典（Python）: [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk/tree/v2.4.1/docs) の `docs/`、`docs_src/`、`examples/`、`src/`
- ライセンス: TypeScript のドキュメントは CC BY 4.0、`examples/` 由来のコードは Apache-2.0（再許諾に未同意の寄稿は MIT）。Python SDK のドキュメントとコードは MIT
- 改変: 文の選択と省略、見出しの再構成、注記の `## Notes` への移動、リンクの書き換え
- 全文: [LICENSE.md](LICENSE.md)
