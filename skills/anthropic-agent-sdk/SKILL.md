---
name: anthropic-agent-sdk
description: >
  Claude Agent SDK (code.claude.com/docs/en/agent-sdk) の TypeScript / Python リファレンス。
  query(), ClaudeAgentOptions / Options, maxTurns,
  custom tools (in-process MCP), createSdkMcpServer, hooks, permissions (canUseTool), subagents,
  sessions (resume / fork), streaming, structured outputs, Agent Skills (SKILL.md),
  hosting / observability、削除済み V2 セッション API (unstable_v2_*)。
user-invocable: false
---

# anthropic-agent-sdk

Claude Agent SDK (code.claude.com/docs/en/agent-sdk) — TypeScript / Python でエージェントをビルドする公式 SDK の
リファレンス。`query()` によるエージェントループ実行、custom tools（in-process MCP）、外部 MCP 接続、hooks、
subagents、permissions（`canUseTool`）、セッションの永続化・再開・分岐、streaming、structured outputs、
本番ホスティングをカバーする。

Claude Code CLI 本体は `anthropic-claude-code` / `anthropic-claude-code-extend`、Messages API 直接呼び出しは
`anthropic-api-core`、Claude API 側の tool use / Agent Skills / MCP は `anthropic-api-tools-mcp` を参照
（本スキルは SDK 経由でエージェントをビルド・運用する側を担当）。

Source: https://code.claude.com/docs/en/agent-sdk 、2026-11-14 取得（その時点の npm `@anthropic-ai/claude-agent-sdk` 0.3.325 / PyPI `claude-agent-sdk` 0.2.182）、2026-12-10 に差分追従（npm `latest` 0.3.337・`next` 0.3.341・GitHub release v0.3.341 / PyPI 0.2.190）。`api-reference/typescript.md` `api-reference/python.md` `control/permissions.md` `control/modifying-system-prompts.md` のみ再取得・更新し、他ページの `last verified` は 2026-11-14 のまま（全ページ再取得はしていない）。

2026-12-23 に TS `latest` 0.3.356 / PyPI 0.2.203（同梱 CLI 2.1.356）への差分を追従。反映先は `api-reference/typescript.md` `api-reference/python.md` `control/permissions.md` `control/modifying-system-prompts.md` `extending/subagents.md` `extending/hooks.md` `extending/mcp.md` `extending/custom-tools.md` `sessions-io/session-storage.md` `sessions-io/sessions.md` `sessions-io/file-checkpointing.md` `samples/permissions.md`。このうち `extending/hooks.md` `extending/mcp.md` `extending/custom-tools.md` `sessions-io/sessions.md` `sessions-io/file-checkpointing.md` `samples/permissions.md` は CHANGELOG / 型定義などに基づく `## Notes` の追記のみで、各ページの出典は再取得していないため `last verified` は据え置き。他のページは `last verified` を更新したが、確認したのは差分の該当項目のみで、ページ全文の再照合は未実施（各ページの `## Notes` に範囲を記載）。

2026-12-26 に TS `latest` 0.3.358 / PyPI 0.2.205（同梱 CLI 2.1.358）を確認した。TS の 0.3.357・0.3.358 は CHANGELOG 上 Claude Code との parity のみで公開型定義（`sdk.d.ts` / `sdk-tools.d.ts`）に差分が無く、Python の 0.2.204・0.2.205 は同梱 CLI と版番号の更新のみのため、各ページは変えていない。

未追従（全文の再照合なし・`last verified` 据え置き）: `getting-started/` の全ページ、`operations/` の全ページ、`control/user-input.md`、`extending/plugins.md` `extending/skills.md` `extending/slash-commands.md` `extending/tool-search.md`、`sessions-io/streaming-output.md` `sessions-io/streaming-vs-single-mode.md` `sessions-io/structured-outputs.md` `sessions-io/todo-tracking.md`、`api-reference/typescript-v2-preview.md`、`samples/permissions.md` 以外の samples、scripts。

## ディレクトリ構成

```text
skills/anthropic-agent-sdk/
  SKILL.md
  references/
    getting-started/
      README.md
      agent-loop.md
      claude-code-features.md
      configuration.md
      examples.md
      migration-guide.md
      overview.md
      quickstart.md
    api-reference/
      README.md
      python.md
      typescript.md
      typescript-v2-preview.md
    extending/
      README.md
      custom-tools.md
      hooks.md
      mcp.md
      plugins.md
      skills.md
      slash-commands.md
      subagents.md
      tool-search.md
    sessions-io/
      README.md
      file-checkpointing.md
      session-storage.md
      sessions.md
      streaming-output.md
      streaming-vs-single-mode.md
      structured-outputs.md
      todo-tracking.md
    control/
      README.md
      modifying-system-prompts.md
      permissions.md
      user-input.md
    operations/
      README.md
      cost-tracking.md
      hosting.md
      observability.md
      secure-deployment.md
      troubleshooting.md
  samples/
    README.md
    minimal-agent.md
    configure-agent.md
    custom-tools.md
    mcp-servers.md
    hooks.md
    permissions.md
    subagents.md
    sessions.md
    streaming.md
    structured-outputs.md
    system-prompts.md
  scripts/
    README.md
    setup.md
    runtime.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（`samples/` `scripts/` は直下の README.md）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Agent SDK の概要・エージェントループの仕組みを知りたい・インストールして最初のエージェントを作りたい・Claude Code SDK からの移行・SDK 内で Claude Code の機能（CLAUDE.md, Agent Skills, hooks）を使いたい・options オブジェクトを組み立てたい（model / fallbackModel, env / cwd / maxTurns / maxBudgetUsd）・セッション中に model や permission mode を変更したい（setModel / setPermissionMode / applyFlagSettings / updateSettings）・動かせるサンプルプロジェクトを探したい（claude-agent-sdk-demos / Claude Cookbook） | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| `query()` や `ClaudeAgentOptions` / `Options` など TypeScript / Python の完全な型・関数シグネチャを確認したい・削除済みの V2 セッション API（`unstable_v2_*`、0.2.x 以前）の移行先を知りたい | api-reference | [references/api-reference/README.md](references/api-reference/README.md) |
| custom tools（in-process MCP, `createSdkMcpServer`）を定義したい・外部 MCP サーバーに接続したい・hooks でツール呼び出しを制御したい・plugins・Agent Skills (SKILL.md) の `skills` オプション・コマンド名による呼び出し（/compact, /clear, カスタムコマンド。slash-commands は skills に統合済み）・subagents・tool search を扱いたい | extending | [references/extending/README.md](references/extending/README.md) |
| セッションの永続化・再開・分岐（resume / fork）・外部ストレージへの保存・file checkpointing・todo 管理・streaming 出力・structured outputs を扱いたい | sessions-io | [references/sessions-io/README.md](references/sessions-io/README.md) |
| system prompt をカスタマイズしたい・permission mode や `canUseTool` で権限制御したい・ユーザー入力/承認フローを扱いたい | control | [references/control/README.md](references/control/README.md) |
| 本番環境へのホスティング・セキュアなデプロイ・OpenTelemetry での observability・コスト/トークン追跡・エラーのトラブルシューティングを知りたい | operations | [references/operations/README.md](references/operations/README.md) |
| 典型的な使い方を知りたい（最小エージェント, options 構成（configure-agent）, custom tools, MCP サーバー接続, hooks, permissions, subagents, セッション継続, streaming, structured outputs, system prompt カスタマイズ） | samples | [samples/README.md](samples/README.md) |
| SDK インストール・API キー設定・ホスティング用テレメトリー環境変数を知りたい | scripts | [scripts/README.md](scripts/README.md) |
