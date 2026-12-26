---
name: openai-api-core
description: >
  OpenAI API (developers.openai.com) Responses API,Decisions API
  text generation,embeddings,gpt-6.3-astra/gpt-6.2-astra/gpt-6.2-sol/gpt-6.1-terra/gpt-6-luna,structured outputs,streaming,function calling,conversation state,prompt caching,reasoning(persistent),audio,background mode,WebSocket mode,webhooks,error codes,rate limits,SDK(Python/JS/.NET/Java/Go/Ruby),openai CLI,Chat Completions/Assistants移行
user-invocable: false
---

# openai-api-core

OpenAI API — Decisions API（`POST /v1/decisions`、GA）と、Responses API を中心としたテキスト生成・構造化出力・ストリーミング・function calling・
会話状態管理をカバーする公式リファレンス。webhooks・エラーコード・レート制限、公式 SDK（Python / JS / .NET / Java / Go / Ruby）、
Chat Completions / Assistants からの移行ガイドを含む。

## ディレクトリ構成

```text
skills/openai-api-core/
  SKILL.md
  references/
    getting-started/
      README.md
      quickstart.md
      concepts.md
      models.md
      models-all.md
      models-compare.md
    responses/
      README.md
      text.md
      conversation-state.md
      prompt-caching.md
      prompt-caching-diagnostics.md
      persistent-reasoning.md
      audio-understanding.md
      reasoning.md
      reasoning-best-practices.md
      background.md
      responses-multi-agent.md
      compaction.md
      deployment-checklist.md
      keep-prefix-unchanged.md
    decisions/
      README.md
      overview.md
      question-types.md
      create-decision.md
    structured-streaming/
      README.md
      structured-outputs.md
      streaming-responses.md
      function-calling.md
      programmatic-tool-calling.md
      async-tool-calling.md
      websocket-mode.md
      steering.md
      prompt-generation.md
    webhooks-errors/
      README.md
      webhooks.md
      realtime-server-controls.md
      error-codes.md
      rate-limits.md
    libraries/
      README.md
      python-sdk.md
      javascript-sdk.md
      dotnet-sdk.md
      java-sdk.md
      go-sdk.md
      ruby-sdk.md
      openai-cli.md
    legacy-migration/
      README.md
      responses-vs-chat-completions.md
      migrate-chat-completions-to-responses.md
      migrate-from-prompt-objects.md
      assistants-to-responses-migration.md
      deprecations.md
  samples/
    README.md
    basic-text-generation.md
    structured-outputs.md
    streaming-responses.md
    multi-turn-conversation.md
    function-calling.md
    webhook-verification.md
    background-responses.md
  scripts/
    README.md
    install.md
    auth.md
    curl-endpoints.md
    cli.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（`samples/` `scripts/` は直下の README.md）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

Agents SDK・組み込みツール（web search / file search / code interpreter / computer use）・MCP 連携は `openai-agents` スキル、
Codex（コーディングエージェント CLI）は `openai-codex` スキルを参照。
Agents API（managed agent harness、sessions / environments）と Agents API multi-agent は `openai-agents` スキル、
GPT-Live（`/v1/live/sessions`）と GPT-Live からの Decisions 連携は `openai-realtime-audio` スキル、
Fast / Ultrafast mode と misalignment monitoring は `openai-platform-ops` スキルの担当。
本スキルは Responses API 本体の呼び出し方・Decisions API・構造化出力・ストリーミング・webhooks・公式 SDK・レガシー移行を担当する。

出典: developers.openai.com/api/docs（Markdown twin、取得日 2026-10-17。models / deprecations / prompt-caching / 関連ページは 2026-11-14、GPT-6.2 対応（models / deprecations / background / prompt-caching / keep-prefix-unchanged / libraries ほか）は 2026-12-10 に更新。GPT-6.3 Astra / persistent reasoning / audio understanding / GPT-6.2 Cyber / 2026-12-11・12-15 の停止は 2026-12-23 に該当箇所だけ更新。changelog は 2026-12-21 まで確認）。`references/decisions/` は 2026-12-26 に取得。2026-12-23 にはコード例のモデル ID を公式現行版へ揃え、Java SDK の版を 5.12.1 に直した（本文は再照合していない）。2026-12-26 に `image.context_compression` と `compaction_model_incompatible` を追加した（prompt-caching / compaction / websocket-mode / error-codes の該当箇所のみ照合）。サイトに版タグなし。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| API キー設定・SDK インストール・最初の API 呼び出しを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| モデル一覧・選定基準・コンテキストウィンドウ/最大出力の比較を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Responses API でテキストを生成する・プロンプト設計の基本を知りたい | responses | [references/responses/README.md](references/responses/README.md) |
| 会話状態の管理（`previous_response_id` / Conversations API）・プロンプトキャッシュを扱いたい | responses | [references/responses/README.md](references/responses/README.md) |
| キャッシュミスの原因を診断したい（prompt cache diagnostics） | responses | [references/responses/README.md](references/responses/README.md) |
| reasoning モデルの `effort`/`summary` 設定（`configuration_update` による会話途中の effort 変更を含む）・background mode（`background_options.completion_window` の割引ウィンドウを含む）・マルチエージェント・compaction を知りたい | responses | [references/responses/README.md](references/responses/README.md) |
| GPT-6.3 Astra の persistent reasoning（最長 24h）や音声ファイル入力（audio understanding）を使いたい | responses | [references/responses/README.md](references/responses/README.md) |
| 会話履歴の prefix 変更で reasoning が破棄されるのを避けたい（append-only 設計・`input_transformations`・`prefix_mismatch`） | responses | [references/responses/README.md](references/responses/README.md) |
| 本番投入前の設計チェックリスト（deployment checklist）を確認したい | responses | [references/responses/README.md](references/responses/README.md) |
| 条件の確率判定・固定選択肢からの選択・ルーブリック採点（分類・ルーティング・優先度付け）を型付きで得たい（Decisions API） | decisions | [references/decisions/README.md](references/decisions/README.md) |
| 構造化出力（JSON Schema, strict mode）を得たい | structured-streaming | [references/structured-streaming/README.md](references/structured-streaming/README.md) |
| SSE ストリーミングでレスポンスを逐次受信したい | structured-streaming | [references/structured-streaming/README.md](references/structured-streaming/README.md) |
| function calling / programmatic tool calling / async tool calling でツールを呼び出したい | structured-streaming | [references/structured-streaming/README.md](references/structured-streaming/README.md) |
| WebSocket 経由で常時接続の agentic ワークフローを組みたい（mid-turn steering・`stream_id` による並行会話を含む） | structured-streaming | [references/structured-streaming/README.md](references/structured-streaming/README.md) |
| Playground の Generate 機能でプロンプト/関数定義/スキーマを自動生成したい | structured-streaming | [references/structured-streaming/README.md](references/structured-streaming/README.md) |
| webhook の受信・検証・Realtime API のサーバー側制御を知りたい | webhooks-errors | [references/webhooks-errors/README.md](references/webhooks-errors/README.md) |
| エラーコード・例外クラス・レート制限とバックオフ戦略を知りたい | webhooks-errors | [references/webhooks-errors/README.md](references/webhooks-errors/README.md) |
| 公式 SDK（Python / JavaScript / .NET / Java / Go / Ruby）の使い方を知りたい | libraries | [references/libraries/README.md](references/libraries/README.md) |
| openai CLI のインストール・コマンドを知りたい | libraries | [references/libraries/README.md](references/libraries/README.md) |
| Responses API と Chat Completions API のどちらを使うか判断したい | legacy-migration | [references/legacy-migration/README.md](references/legacy-migration/README.md) |
| Chat Completions / Assistants から Responses API へ移行したい・非推奨スケジュールを知りたい | legacy-migration | [references/legacy-migration/README.md](references/legacy-migration/README.md) |
| 管理された `prompt` オブジェクトからコード内バージョン管理へ移行したい | legacy-migration | [references/legacy-migration/README.md](references/legacy-migration/README.md) |
| 典型的な使い方を知りたい（テキスト生成, 構造化出力, ストリーミング, 会話継続, function calling, webhook 検証, background 実行等） | samples | [samples/README.md](samples/README.md) |
| インストール・認証設定・curl でのエンドポイント呼び出し・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
