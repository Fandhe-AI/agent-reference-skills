---
name: cloudflare-agents
description: >
  Cloudflare Agents SDK (agents パッケージ、Durable Objects 上) の
  参照。Agent class、harness (Pi / Think / OpenCode / Claude Code / Codex)、Sessions / Context、state / setState、this.sql、schedule、@callable RPC、routeAgentRequest、
  useAgent / AgentClient、AIChatAgent、human-in-the-loop、McpAgent (リモート MCP サーバー)、
  MCPClientManager、browser / code execution tools。
  openai-agents・anthropic-agent-sdk とは別。MCP 仕様は mcp-spec。
user-invocable: false
---

# Cloudflare Agents SDK リファレンス

Cloudflare Agents SDK（npm `agents`）を扱う。Durable Objects 上で動く状態保持型エージェントの `Agent` クラス、state / SQL / スケジューリング / `@callable` RPC / WebSocket・HTTP ルーティング、チャット（`AIChatAgent`）、リモート MCP サーバー公開（`McpAgent`）と MCP クライアント（`MCPClientManager`）、Think などの harness、モデルプロバイダー（`createAI`）、ツール群（browser / Code Mode / web fetch・search / sandbox / x402・MPP 課金）、Agent skills（agents SDK）を参照する。

## 対象バージョン

- 2026-12-26 追従: `cloudflare-docs` production `f49b5fc508f04a2397764b2a5e27b3d723f01464` との差分（`548ef49a0` 起点）を反映。tracing の「MCP tool calls」節、例のモデル ID の刷新。該当ページの Notes に記載し、他のページは再取得していない
- agents 0.38.1、@cloudflare/ai-chat 0.13.0、@cloudflare/think 0.26.1
- 出典: developers.cloudflare.com（公式 Markdown twin）。docs にタグが無いため、`cloudflare/cloudflare-docs` の production SHA `548ef49a0`、取得日 2026-12-23 で pin（旧 pin は `9849621` / 2026-12-09、`34d908a` / 2026-11-14、初回 `d0995b9` / 2026-11-03）
- 反映範囲: `9849621` からの差分があるページだけを更新した。他のページは再取得しておらず、`Source:` の pin は `9849621` 以前のまま。`references/harnesses/{build-your-own,codex,exo,nanocode,self-modifying}.md` と `references/concepts/harness.md` は `34d908a` から `548ef49a0` まで原文に変更なし（旧版 0.31.0 / 0.32.0 への言及は履歴として原文どおり）
- MCP パッケージのインストール版は、agents 0.38.1 で解決できるように公式の固定版から引き上げている（各ページの `Adapted` 行と Notes）

## 他スキルとの使い分け

- cloudflare-stateful: Durable Objects 基盤そのもの（クラス定義・storage API・alarms・Workflows 等）。本スキルは DO の上に載る Agents SDK の `Agent` クラス以降を扱う
- cloudflare-ai: Workers AI・AI Gateway・Vectorize・AI Search のモデル推論基盤。本スキルは `createAI` 経由でエージェントからモデルを呼ぶ側のみ扱う
- cloudflare-sandbox-containers: Sandbox SDK / Containers 本体。本スキルはエージェントにサンドボックスを接続するツール（`tools/sandbox.md`）のみ扱う
- cloudflare-workers: Worker のランタイム API・env bindings・service bindings・RPC
- cloudflare-wrangler: Wrangler CLI・`wrangler.jsonc` のキー仕様・テスト基盤。本スキルの `scripts/` はエージェント固有のコマンド（create / dev / deploy / MCP Inspector）のみ
- vercel-ai-sdk: AI SDK（`ai` / `@ai-sdk/*`）本体。本スキルは `AIChatAgent` や `createAI` から AI SDK を使う接点のみ扱う
- mcp-spec: MCP プロトコル仕様そのもの。本スキルは Agents SDK 上の MCP サーバー公開（`McpAgent`）・クライアント接続（`MCPClientManager`）の実装を扱う
- anthropic-claude-code-extend: Claude Code から MCP サーバーへ接続する設定は別スキル。本スキルの MCP は Cloudflare Workers 上で公開・接続する側
- anthropic-api-tools-mcp: Claude API の MCP connector・tool use は別スキル
- openai-agents: OpenAI Agents SDK（Python / TypeScript、handoffs・guardrails・tracing）は別物。本スキルの `agents` パッケージは Cloudflare 製
- openai-apps-sdk: ChatGPT 内アプリを MCP サーバーとして公開する SDK は別物
- anthropic-agent-sdk: Claude Agent SDK（自前ホスト型のエージェントループ）は別物。本スキルは Durable Objects 上でホストされる Cloudflare のエージェント
- 「Agent skills (agents SDK)」（`references/agent-skills/` と `references/tools/skills-tools.md`）は Agents SDK が提供するスキル読み込み機能であり、Claude Code の Agent Skills（SKILL.md）や本リポジトリのスキルとは別物。SKILL.md 形式の仕様自体は `references/concepts/agent-skills.md` にあるが、Claude Code 側の skills 設定は anthropic-claude-code-extend を参照

## ディレクトリ構成

```text
skills/cloudflare-agents/
  SKILL.md
  references/
    agent-class/
      README.md
      agent-tools.md
      autonomous-responses.md
      callable-methods.md
      chat-agents-advanced.md
      chat-agents.md
      chat-sdk.md
      client-sdk.md
      durable-execution.md
      email.md
      internals.md
      overview.md
      push-notifications.md
      queue-tasks.md
      retries.md
      routing.md
      run-workflows.md
      schedule-tasks.md
      state.md
      sub-agents.md
      voice.md
      webhooks.md
      websockets.md
    runtime/
      README.md
      build-a-capability.md
      capabilities.md
      custom-routing.md
      diagnostics-channels.md
      get-current-agent.md
      http-sse.md
      job-queue.md
      lifecycle-api.md
      lifecycle.md
      mcp-client-manager.md
      overview.md
      routing-authentication.md
      routing-options.md
      routing.md
      scheduler.md
      sessions.md
      state.md
      streams.md
      tracing.md
      websockets.md
    concepts/
      README.md
      agent-skills.md
      agentic-patterns.md
      calling-llms.md
      context.md
      getting-started.md
      harness.md
      human-in-the-loop.md
      limits.md
      long-running-agents.md
      sessions.md
      tools.md
      what-are-agents.md
      workflows.md
    tools/
      README.md
      ai-search.md
      browser-internal-hostnames.md
      browser-legacy.md
      browser-live-view-recording.md
      browser.md
      codemode-ai-sdk.md
      codemode-api-reference.md
      codemode-browser.md
      codemode-durable-runtime.md
      codemode-how-it-works.md
      codemode-mcp.md
      codemode-openapi.md
      codemode-overview.md
      codemode-tanstack-ai.md
      filesystem.md
      mcp-client-tools.md
      payments-mpp-accept.md
      payments-mpp-charge-http.md
      payments-mpp-pay-agents-sdk.md
      payments-mpp.md
      payments-overview.md
      payments-x402-charge-http.md
      payments-x402-charge-mcp.md
      payments-x402-coding-tools.md
      payments-x402-pay-agents-sdk.md
      payments-x402.md
      sandbox.md
      skills-tools.md
      web-fetch.md
      web-search.md
    models/
      README.md
      ai-sdk.md
      overview.md
      pi-ai.md
    mcp/
      README.md
      agent-api.md
      authorization.md
      build-codemode-mcp-server.md
      client-api.md
      community-mcp-server.md
      connect-mcp-client.md
      governance.md
      handler-api.md
      migrate-to-mcp-sdk-v2.md
      oauth-mcp-client.md
      overview.md
      remote-mcp-server.md
      securing-mcp-server.md
      servers-for-cloudflare.md
      test-remote-mcp-server.md
      tools.md
      transport.md
    agent-skills/
      README.md
      execution.md
      overview.md
      source-code.md
      source-computer.md
      source-r2.md
    harnesses/
      README.md
      build-your-own.md
      claude-code.md
      codex.md
      exo.md
      nanocode.md
      opencode.md
      overview.md
      pi.md
      self-modifying.md
      think-actions.md
      think-channels-messengers.md
      think-client-tools.md
      think-configuration.md
      think-context.md
      think-getting-started.md
      think-lifecycle-hooks.md
      think-overview.md
      think-recovery.md
      think-scheduled-tasks-workflows.md
      think-sessions.md
      think-sub-agents-submissions.md
      think-tools.md
  samples/
    README.md
    browser-agent-tools.md
    browser-puppeteer-extract.md
    chat-agent.md
    durable-object-lifecycle.md
    email-agent-secure-reply.md
    slack-agent.md
    testing-agent-vitest.md
    voice-agent.md
  scripts/
    README.md
    create-project.md
    deploy.md
    dev-test.md
    install.md
    mcp.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリ（agent-class / runtime / concepts / tools / models / mcp / agent-skills / harnesses / samples / scripts）を探す
2. そのカテゴリの `references/{category}/README.md`（samples / scripts は直下の `README.md`）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

`agent-class/` は `Agent` クラスの機能別ガイド、`runtime/` は SDK ランタイム層（lifecycle・routing・scheduler・sessions・tracing 等）のリファレンス。両者で同名のページ（`state` / `routing` / `websockets`）があるため、README の説明で選ぶ。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Agent class の state / setState・this.sql・schedule・`@callable` RPC を使いたい | agent-class | [references/agent-class/README.md](references/agent-class/README.md) |
| チャットエージェント（AIChatAgent）・useAgent / AgentClient・WebSocket クライアントを実装したい | agent-class | [references/agent-class/README.md](references/agent-class/README.md) |
| email・voice・webhooks・push notifications・Workflows 連携を組み込みたい | agent-class | [references/agent-class/README.md](references/agent-class/README.md) |
| sub-agents・retries・durable execution・queue tasks を扱いたい | agent-class | [references/agent-class/README.md](references/agent-class/README.md) |
| routeAgentRequest・ルーティングオプション・認証を設定したい | runtime | [references/runtime/README.md](references/runtime/README.md) |
| Lifecycle・Scheduler・Sessions・streams・tracing・diagnostics channels を調べたい | runtime | [references/runtime/README.md](references/runtime/README.md) |
| 既存 Durable Object に capability を追加したい（build-a-capability・get-current-agent） | runtime | [references/runtime/README.md](references/runtime/README.md) |
| MCPClientManager でランタイムから MCP サーバーへ接続したい | runtime | [references/runtime/README.md](references/runtime/README.md) |
| エージェントの定義・4 要素・クイックスタートを知りたい | concepts | [references/concepts/README.md](references/concepts/README.md) |
| agentic patterns・long-running agents・human-in-the-loop・Workflows の考え方を知りたい | concepts | [references/concepts/README.md](references/concepts/README.md) |
| 同時実行・ストレージ・計算時間の制限を確認したい | concepts | [references/concepts/README.md](references/concepts/README.md) |
| 会話 transcript（Sessions・branches・compaction）と model context（system prompt / tools / skills / memory・prompt caching）を理解したい | concepts | [references/concepts/README.md](references/concepts/README.md) |
| browser ツール・Browser Run・Live View を使いたい | tools | [references/tools/README.md](references/tools/README.md) |
| Code Mode（codemode・connectors・durable runtime）を使いたい | tools | [references/tools/README.md](references/tools/README.md) |
| web fetch / web search / sandbox / filesystem / AI Search ツールを使いたい | tools | [references/tools/README.md](references/tools/README.md) |
| x402 / MPP でエージェントの課金・支払いを実装したい | tools | [references/tools/README.md](references/tools/README.md) |
| createAI でモデルプロバイダー（AI SDK / Pi AI）を設定したい | models | [references/models/README.md](references/models/README.md) |
| Workers AI・AI Gateway のモデルをエージェントから呼びたい | models | [references/models/README.md](references/models/README.md) |
| McpAgent でリモート MCP サーバーを公開したい | mcp | [references/mcp/README.md](references/mcp/README.md) |
| MCP の認可（workers-oauth-provider）・セキュリティ・ガバナンスを設定したい | mcp | [references/mcp/README.md](references/mcp/README.md) |
| MCP クライアントとして外部 MCP サーバーへ接続（OAuth 含む）したい | mcp | [references/mcp/README.md](references/mcp/README.md) |
| MCP の transport・リモート MCP サーバーのテスト・MCP SDK v2 移行を知りたい | mcp | [references/mcp/README.md](references/mcp/README.md) |
| Agent skills (agents SDK) の読み込み元（コード / Computer / R2）と実行方法を知りたい | agent-skills | [references/agent-skills/README.md](references/agent-skills/README.md) |
| Think harness の設定・ツール・lifecycle hooks・recovery を調べたい | harnesses | [references/harnesses/README.md](references/harnesses/README.md) |
| Pi / OpenCode / Claude Code / Codex harness（コンテナ実行）を使いたい、harness を比較・選定したい | harnesses | [references/harnesses/README.md](references/harnesses/README.md) |
| Think の sub-agents・scheduled tasks・channels / messengers を扱いたい | harnesses | [references/harnesses/README.md](references/harnesses/README.md) |
| 自前 harness（Sessions / Streams / Tasks / HarnessStore）・Nanocode・Exo・self-modifying を調べたい | harnesses | [references/harnesses/README.md](references/harnesses/README.md) |
| harness の概念（brain と hands、ループの置き場所）を知りたい | concepts | [references/concepts/README.md](references/concepts/README.md) |
| 典型的な使い方を知りたい（チャット / email / Slack / voice / browser / テストの実例） | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンド（create / wrangler dev / deploy / MCP Inspector）を知りたい | scripts | [scripts/README.md](scripts/README.md) |
