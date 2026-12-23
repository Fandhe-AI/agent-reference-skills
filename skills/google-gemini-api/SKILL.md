---
name: google-gemini-api
description: >
  Google Gemini API (Gemini Developer API) の Interactions API, generateContent,
  GenAI SDK (google-genai / @google/genai), Gemini 4 Neon / Carbon / Hydrogen, Decisions API, Live API,
  ephemeral tokens, Managed Agents, Deep Research, function calling, Google Search grounding, File Search,
  Files API, thought signatures, Nano Banana 3, Omni, Veo, Lyria, Batch API, Flex / Priority, OpenAI 互換, gemini-api。
user-invocable: false
---

# Google Gemini API

Google Gemini API (Gemini Developer API, `ai.google.dev`) のリファレンススキル。Interactions API を中心に、generateContent・Live API・Managed Agents・各種ツール・メディア生成・運用・移行を収録する。

## 対象バージョン

- Docs fetched 2026-11-14。2026-12-10 に changelog / models / deprecations / libraries と新モデル 3 ページ（Neon・Nano Banana 3・Gemini 4 Live）を再取得（URL に版なし。Markdown twin は `https://aistudio.google.com/docs/<slug>.md`）。公式ドキュメントは `ai.google.dev/gemini-api/docs` から `aistudio.google.com/docs`（API リファレンスは `aistudio.google.com/api-reference`）へ移転済みで、旧 URL は 301 で解決する。既存ページの `source:` は旧 `ai.google.dev` URL のまま（新規ページは新ホスト）。
- API: Interactions API v1 (GA) / v1beta。SDK 3.x の既定は `v1`（2.x は `v1beta`）。Live API・Ephemeral Tokens・Agents / Managed Agents・Webhooks・Explicit Context Caching は `v1beta` のみのため、SDK 3.x では `api_version="v1beta"` を明示する（`migration/api-versions.md`）
- 最新モデル: Gemini 4 Neon（2026-11-18 GA、有料のみ）/ Gemini 4 Carbon（11-10 GA）/ Gemini 4 Hydrogen（11-12 GA、`xhigh` thinking level）/ Gemini 4 Live・Live Translate（12-02）/ Nano Banana 3（`gemini-nano-banana-3`、12-08 GA）/ Gemini 3.8 系。Gemini 4 Argon は非推奨（2026-12-15 に `gemini-4-carbon` へ自動ルーティング）。Carbon / Argon の導入価格は 11-30 終了。Decisions API（Gemini Decision 1、11-11）。Gemini API CLI `gemini-api`（beta）
- 停止予定: `lyria-realtime-exp` と Live Music API（`live.music.connect`）は 2026-12-15 停止（代替なし。非リアルタイムは `lyria-3.5`）
- SDK（2026-12-10 実測。2026-11-14 の値は括弧内）:
  - `google-genai` 3.9.0 (PyPI)（3.3.0）
  - `@google/genai` 3.9.0 (npm latest)（3.3.0）
  - `google.golang.org/genai` v1.82.0（v1.77.0）
  - `com.google.genai:google-genai` 2.8.0 (Maven)（2.3.0）
  - `Google.GenAI` 2.5.0 (NuGet)（2.1.0）
- SDK 3.0 の破壊的変更: 既定 API version が `v1`、Python は既定 HTTP クライアントが `httpx2`、JS は Node.js 22 以上必須、`CodeExecutionResultStep.result` が union 型（`getting-started/libraries.md`）
- SDK の GitHub 原本はリポジトリ googleapis/python-genai・js-genai のタグ `v3.9.0`、googleapis/go-genai のタグ `v1.82.0`。前回は `v3.3.0` / `v1.77.0`、旧 baseline は `v2.31.0` / `v2.30.0` / `v1.75.0`
- 未追従: 2026-10-16 / 11-14 取得の既存ページのうち、changelog に変更が載っていないページは再取得していない。changelog（2026-11-17 〜 12-08）の次の項目は本文未収録: Genie 4（`genie-4`）、Tool retrieval（Preview）、Mid-conversation system instructions（`system_input` step）、Office / OpenDocument ファイルの入力とスライス、Gemini 3.5 Transcribe の voice editing、Gemini 4 の durable implicit caching、Managed Agents Dashboard、Gemini 4 Live Translate のモデルカード。`generate-content/` `interactions-core/` `media-generation/image-generation.md` の Nano Banana 3 固有パラメータ、`live-realtime/` の `gemini-4-live` 対応は未更新（`gemini-3.8-live` の例が残る）。Python / JS 3.4.0〜3.9.0 と Go / Maven / NuGet の破壊的変更は未調査（Python のリリースノートのみ確認）

## 近接スキルとの棲み分け

- Core（interactions-core / rest-reference / テキスト生成・ストリーミング・構造化出力）と移行・OpenAI 互換: `openai-api-core`、`anthropic-api-core` とは別物
- managed-agents: `anthropic-managed-agents`、`anthropic-agent-sdk`、`openai-agents`、`hermes-agent` とは別物。managed-agents の hooks は `anthropic-claude-code-extend`、`lefthook`、`react-hook-form`、`fastify` の hooks とは別物
- tools-grounding（function calling・Remote MCP・computer use・file search・google search）: `anthropic-api-tools-mcp`、`openai-agents` とは別物。file search / embeddings は `upstash`、`fandhe-db` の vector 検索とは別物
- live-realtime / ephemeral tokens / speech generation: `openai-realtime-audio` とは別物
- media-generation（Nano Banana, Omni, Veo）: `openai-images-video` とは別物
- platform-ops の batch / webhooks: `anthropic-api-core`、`openai-api-core`、`stripe`、`inngest` とは別物
- getting-started/coding-agents の `gemini-api-dev` スキルと Gemini Docs MCP は本リポジトリのスキルでも Claude Code の Agent Skills (`anthropic-claude-code-extend`) でもない
- Gemini CLI は `google-gemini-cli`、後継の Google Antigravity は `google-antigravity` の担当（いずれも別製品）
- Firebase AI Logic は対象外

## ディレクトリ構成

```text
skills/google-gemini-api/
  SKILL.md
  references/
    getting-started/
      README.md
      overview.md  get-started.md  interactions-overview.md  libraries.md
      api-key.md  oauth.md  available-regions.md  coding-agents.md  cli.md
    interactions-core/
      README.md
      text-generation.md  streaming.md  structured-output.md  thinking.md
      background-execution.md  implicit-caching.md  long-decode.md  optimization.md
      prompting-strategies.md  safety-guidance.md  safety-settings.md  decisions-api.md
    generate-content/
      README.md
      overview.md  get-started.md  text-generation.md  structured-output.md
      thinking.md  thought-signatures.md  function-calling.md  grounding-tools.md
      tool-combination.md  explicit-caching.md  files.md  multimodal-understanding.md
      image-generation.md  speech-generation.md  music-generation.md  robotics.md
      tokens.md  inference-options.md  gemini-3-guide.md
    multimodal-input/
      README.md
      image-understanding.md  audio-understanding.md  video-understanding.md
      document-processing.md  transcribe.md  files-api.md  file-input-methods.md
      media-resolution.md  tokens.md  long-context.md  embeddings.md  robotics-er.md
    tools-grounding/
      README.md
      tools-overview.md  function-calling.md  tool-combination.md  google-search.md
      maps-grounding.md  url-context.md  code-execution.md  computer-use.md  file-search.md
    live-realtime/
      README.md
      overview.md  get-started-sdk.md  get-started-websocket.md  capabilities.md
      tool-use.md  session-management.md  best-practices.md  thinking.md
      live-translate.md  live-transcribe.md  realtime-music-generation.md  ephemeral-tokens.md
    media-generation/
      README.md
      image-generation.md  omni.md  veo.md  speech-generation.md
      voice-design.md  voice-replication.md  voice-remixing.md  music-generation.md  lyria-prompt-guide.md
    managed-agents/
      README.md
      agents-overview.md  quickstart.md  antigravity-agent.md  custom-agents.md
      deep-research.md  environments.md  credentials.md  hooks.md
    platform-ops/
      README.md
      batch-api.md  flex-inference.md  priority-inference.md  webhooks.md
      rate-limits.md  pricing.md  billing.md  api-errors.md
      troubleshooting.md  zero-data-retention.md  logs-datasets.md
    models/
      README.md
      models-catalog.md  gemini-4-3-models.md  gemini-2-models.md  gemini-3-developer-guide.md
      whats-new-gemini-4-carbon.md  whats-new-gemini-4-hydrogen.md  whats-new-gemini-4-argon.md  whats-new-gemini-4-neon.md
      whats-new-gemini-3-8.md  whats-new-gemini-3-7.md  whats-new-gemini-3-6.md  whats-new-gemini-3-5.md
      agent-models.md  audio-live-models.md  image-video-models.md  music-models.md
      embedding-models.md  specialized-models.md
    migration/
      README.md
      migrate-to-interactions.md  interactions-breaking-changes-may-2026.md  migrate-genai-sdk.md
      api-versions.md  deprecations.md  openai-compatibility.md  developer-api-vs-platform.md
    rest-reference/
      README.md
      overview.md  all-methods.md  interactions-v1.md  interactions-v1beta.md
      generate-content.md  models.md  tokens.md  files.md  caching.md  embeddings.md  batch.md
      decisions.md  file-search-stores.md  file-search-documents.md  live.md  live-music.md
      agents.md  environments.md  credentials.md  triggers.md  webhooks.md  voices.md
  samples/
    README.md
    get-started-first-call.md  multi-turn-previous-interaction-id.md
    structured-output-json-schema.md  function-calling-loop.md
    google-search-grounding-citations.md  files-api-upload-and-reference.md
    live-api-websocket-audio-session.md  ephemeral-token-issuance.md
    managed-agent-quickstart.md  deep-research-background.md
    batch-api-inline-requests.md  migrate-generate-content-to-interactions.md
    nano-banana-image-generate-edit.md
    partner-crewai.md  partner-langgraph.md  partner-llamaindex.md
    partner-temporal-durable-agent.md  partner-vercel-ai-sdk.md
  scripts/
    README.md
    install.md  api-key-env.md  rest-curl.md  api-version.md  coding-agent-setup.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 新規コードは Interactions API（`interactions-core`）を第一候補とし、旧 generateContent は `generate-content`、移行は `migration` を引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Gemini API の全体像・クイックスタート・SDK (3.x の破壊的変更含む)・`gemini-api` CLI・API キー・OAuth・提供地域を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Interactions API でテキスト生成・ストリーミング・構造化出力・thinking (`xhigh` 含む)・Decisions API (Gemini Decision 1) を使いたい | interactions-core | [references/interactions-core/README.md](references/interactions-core/README.md) |
| background 実行・implicit caching・long decode・safety settings・プロンプト設計 | interactions-core | [references/interactions-core/README.md](references/interactions-core/README.md) |
| 旧 generateContent API の使い方（thought signatures・explicit caching・トークン計数） | generate-content | [references/generate-content/README.md](references/generate-content/README.md) |
| 画像・音声・動画・PDF の理解、Files API、media resolution、embeddings | multimodal-input | [references/multimodal-input/README.md](references/multimodal-input/README.md) |
| function calling・Google Search / Maps grounding・URL context・code execution・computer use・File Search | tools-grounding | [references/tools-grounding/README.md](references/tools-grounding/README.md) |
| Live API（WebSocket / SDK）・セッション管理・ephemeral tokens・live translate / transcribe | live-realtime | [references/live-realtime/README.md](references/live-realtime/README.md) |
| 画像生成 (Nano Banana)・Omni・Veo・TTS・音楽生成 (Lyria)・voice design / remixing | media-generation | [references/media-generation/README.md](references/media-generation/README.md) |
| Managed Agents・Antigravity agent・Deep Research・environments・credentials・hooks | managed-agents | [references/managed-agents/README.md](references/managed-agents/README.md) |
| Batch API・Flex / Priority inference・webhooks・rate limits・pricing・エラー対処 | platform-ops | [references/platform-ops/README.md](references/platform-ops/README.md) |
| モデル一覧・世代別 what's new (Gemini 4 Neon / Carbon / Hydrogen / Argon, 3.8)・埋め込み / 音声 / 画像動画 / agent モデル | models | [references/models/README.md](references/models/README.md) |
| generateContent から Interactions への移行・SDK 移行・破壊的変更・非推奨・OpenAI 互換 | migration | [references/migration/README.md](references/migration/README.md) |
| REST エンドポイント・リクエスト / レスポンス仕様 (v1 / v1beta) を確認したい | rest-reference | [references/rest-reference/README.md](references/rest-reference/README.md) |
| 典型的な使い方を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・API キー設定・curl・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
