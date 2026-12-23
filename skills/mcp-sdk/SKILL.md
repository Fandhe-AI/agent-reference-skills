---
name: mcp-sdk
description: >
  MCP 公式 SDK（Model Context Protocol、TypeScript SDK v2 = 2.6.0）リファレンス。@modelcontextprotocol/server / client、McpServer,
  registerTool / registerResource / registerPrompt, serveStdio, createMcpHandler, inputRequired / elicitInput,
  completable, TasksExtension, EventsExtension, loadSkills, ProtocolError。プロトコル仕様は mcp-spec。
user-invocable: false
---

# MCP SDK

Model Context Protocol の公式 SDK の利用法リファレンス。現時点の収録範囲は TypeScript SDK の導入とサーバー実装。

## 対象バージョン

| SDK | 版 | tag / commit |
| --- | --- | --- |
| TypeScript `@modelcontextprotocol/server` / `client` | 2.6.0 | `v2.6.0` = `fae78de4b96fac9a5999e8dbbaf089750e60461f` |

v1（`@modelcontextprotocol/sdk`）は対象外。v1 と v2 は import パスが異なる。

## 他スキルとの使い分け

- MCP のプロトコル仕様そのもの: `mcp-spec`
- Cloudflare の `McpAgent`: `cloudflare-agents`
- Claude Code などのホスト側の MCP 設定: 各ホストのスキル

## ディレクトリ構成

```text
mcp-sdk/
├── SKILL.md
├── LICENSE.md
└── references/
    ├── ts-get-started/
    │   ├── README.md
    │   ├── overview.md
    │   ├── first-server.md
    │   ├── real-host.md
    │   ├── first-client.md
    │   └── packages.md
    └── ts-servers/
        ├── README.md
        ├── tools.md
        ├── resources.md
        ├── skills.md
        ├── events.md
        ├── events-webhooks.md
        ├── prompts.md
        ├── completion.md
        ├── logging-progress-cancellation.md
        ├── elicitation.md
        ├── sampling.md
        ├── input-required.md
        ├── tasks.md
        ├── notifications.md
        └── errors.md
```

## 探索手順

1. 下の表でタスクに合うカテゴリを選ぶ
2. カテゴリの `README.md` で該当ページを特定する
3. 該当ページだけを読む。長いページは見出しで該当節に絞る
4. 非推奨・experimental の有無を各ページの `## Notes` で確認する

## タスク → カテゴリ

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| SDK の概要、最初のサーバー / クライアント、ホスト登録、パッケージ構成 | ts-get-started | [references/ts-get-started/README.md](references/ts-get-started/README.md) |
| tools / resources / prompts / completion の公開 | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |
| ユーザー入力の要求（elicitation / sampling / input_required） | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |
| 通知、ログ、進捗、キャンセル、エラー | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |
| 拡張（skills / events / tasks） | ts-servers | [references/ts-servers/README.md](references/ts-servers/README.md) |

## 出典・ライセンス・改変

- 出典: [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.6.0/docs) の `docs/`（`skills` ページは `skills/mcp-typescript-sdk-skills/references/server.md` も使用）
- ライセンス: ドキュメントは CC BY 4.0、`examples/` 由来のコードは Apache-2.0（再許諾に未同意の寄稿は MIT）。Python SDK は MIT（該当ページは未収録）
- 改変: 文の選択と省略、見出しの再構成、注記の `## Notes` への移動、リンクの書き換え
- 全文: [LICENSE.md](LICENSE.md)
