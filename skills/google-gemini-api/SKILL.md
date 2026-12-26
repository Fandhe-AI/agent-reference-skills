---
name: google-gemini-api
description: >
  Google Gemini API (Gemini Developer API)
  Interactions API、generateContent、GenAI SDK (google-genai/@google/genai)、Gemini Helium、Gemini 4
  Neon/Carbon/Hydrogen、Decisions API、Live API (1/Duplex)、ephemeral tokens、Managed Agents、Deep
  Research、function calling、Google Search grounding、File Search、Files API、thought signatures、Nano
  Banana 3、Omni、Veo、Lyria、Genie、Batch API、Flex/Priority、OpenAI 互換、gemini-api。
user-invocable: false
---

# Google Gemini API

Google Gemini API (Gemini Developer API, `aistudio.google.com/docs`。旧 `ai.google.dev/gemini-api/docs`) のリファレンススキル。Interactions API を中心に、generateContent・Live API・Managed Agents・各種ツール・メディア生成・運用・移行を収録する。

## 対象バージョン

- Docs fetched 2026-10-16 〜 12-10、差分は 2026-12-23 に取得（URL に版なし。Markdown twin は `https://aistudio.google.com/docs/<slug>.md`）。2026-12-23 に触れていないページ・記述は各ページ記載の取得日のまま。2026-12-26 に `getting-started/cli.md`（Gemini API CLI）を公式現行版で取り直した（このページのみ）。公式ドキュメントは `ai.google.dev/gemini-api/docs` から `aistudio.google.com/docs`（API リファレンスは `aistudio.google.com/api-reference`）へ移転済みで、旧 URL は 301 で解決する。旧ページの `source:` は旧 `ai.google.dev` URL のまま。
- API: Interactions API v1 (GA) / v1beta。SDK 3.x の既定は `v1`（2.x は `v1beta`）。Live API・Ephemeral Tokens・Agents / Managed Agents・Webhooks・Explicit Context Caching は `v1beta` のみのため、SDK 3.x では `api_version="v1beta"` を明示する（`migration/api-versions.md`）
- 最新モデル: Gemini Helium（`gemini-helium`、2026-12-18 GA）/ Gemini Live 1（`gemini-live-1`、12-16 GA）/ Gemini Live Duplex 1（`gemini-live-duplex-1`、Live Interactions API のみ、v1beta）/ Gemini Neon・Carbon・Hydrogen（旧称 Gemini 4 Neon など。モデル ID は `gemini-4-*` のまま）/ Nano Banana 3 / Lyria 4 / Decision 2 / Transcribe 1 / Genie 4。Gemini 4 Argon は非推奨（`gemini-4-carbon` へルーティング）。Gemini API CLI `gemini-api`（beta）
- 停止済み: `lyria-realtime-exp` と Live Music API（`live.music.connect`）は 2026-12-15 停止（代替の自動ルーティングなし。非リアルタイムは `lyria-4` / `lyria-3.5`）
- SDK（2026-12-23 実測）:
  - `google-genai` 3.12.0 (PyPI)
  - `@google/genai` 3.12.0 (npm latest)
  - `google.golang.org/genai` v1.85.0
  - `com.google.genai:google-genai` 2.12.0 (Maven)
  - `Google.GenAI` 2.7.0 (NuGet)
- SDK 3.0 の破壊的変更: 既定 API version が `v1`、Python は既定 HTTP クライアントが `httpx2`、JS は Node.js 22 以上必須、`CodeExecutionResultStep.result` が union 型（`getting-started/libraries.md`）
- SDK の GitHub 原本はリポジトリ googleapis/python-genai・js-genai のタグ `v3.12.0`、googleapis/go-genai のタグ `v1.85.0`
- 未追従（2026-12-23 時点）:
  - Nano Banana 3 の新機能（`media-generation/image-generation.md`、`generate-content/image-generation.md`）
  - Managed Agents Dashboard、Agents REST の Agent Templates / update 系（`managed-agents/`、`rest-reference/agents.md`）
  - 上記以外の既存ページは、changelog に変更が載らない限り再取得していない（コード例に旧モデル ID が残る）

## 近接スキルとの棲み分け

- Core（interactions-core / rest-reference / テキスト生成・ストリーミング・構造化出力）と移行・OpenAI 互換: `openai-api-core`、`anthropic-api-core` とは別物
- managed-agents: `anthropic-managed-agents`、`anthropic-agent-sdk`、`openai-agents`、`hermes-agent` とは別物。managed-agents の hooks は `anthropic-claude-code-extend`、`lefthook`、`react-hook-form`、`fastify` の hooks とは別物
- tools-grounding（function calling・Remote MCP・computer use・file search・google search）: `anthropic-api-tools-mcp`、`openai-agents` とは別物。file search / embeddings は `upstash`、`fandhe-db` の vector 検索とは別物
- live-realtime / ephemeral tokens / speech generation: `openai-realtime-audio` とは別物
- media-generation（Nano Banana, Omni, Veo）: `openai-images-video` とは別物
- platform-ops の batch / webhooks: `anthropic-api-core`、`openai-api-core`、`stripe`、`inngest` とは別物
- getting-started/coding-agents の `gemini-api-dev` スキルと Gemini Docs MCP は本リポジトリのスキルでも Claude Code の Agent Skills (`anthropic-claude-code-extend`) でもない
- Gemini CLI は `google-gemini-cli`、後継の Google Antigravity は `google-antigravity` の担当（いずれも別製品）
- Firebase AI Logic（Web SDK `firebase/ai` から Gemini API を呼ぶ）は対象外。`firebase-auth-ai` を使う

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
      mid-conversation-instructions.md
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
      tool-retrieval.md
    live-realtime/
      README.md
      overview.md  get-started-sdk.md  get-started-websocket.md  capabilities.md
      tool-use.md  session-management.md  best-practices.md  thinking.md
      live-translate.md  live-transcribe.md  realtime-music-generation.md  ephemeral-tokens.md
      live-interactions.md  duplex.md
    media-generation/
      README.md
      image-generation.md  omni.md  veo.md  speech-generation.md
      voice-design.md  voice-replication.md  voice-remixing.md  music-generation.md  lyria-prompt-guide.md
      genie.md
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
      whats-new-gemini-helium.md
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
| Interactions API でテキスト生成・ストリーミング・構造化出力・thinking (`xhigh` 含む)・Decisions API (Gemini Decision 1 / 2) を使いたい | interactions-core | [references/interactions-core/README.md](references/interactions-core/README.md) |
| background 実行・implicit caching・long decode・safety settings・プロンプト設計・mid-conversation system instructions (`system_input`) | interactions-core | [references/interactions-core/README.md](references/interactions-core/README.md) |
| 旧 generateContent API の使い方（thought signatures・explicit caching・トークン計数） | generate-content | [references/generate-content/README.md](references/generate-content/README.md) |
| 画像・音声・動画・PDF の理解、Files API、media resolution、embeddings | multimodal-input | [references/multimodal-input/README.md](references/multimodal-input/README.md) |
| function calling・Google Search / Maps grounding・URL context・code execution・computer use・File Search・Tool retrieval (`defer_loading`) | tools-grounding | [references/tools-grounding/README.md](references/tools-grounding/README.md) |
| Live API（WebSocket / SDK）・セッション管理・ephemeral tokens・live translate / transcribe・Live Interactions API (WebRTC)・Live Duplex | live-realtime | [references/live-realtime/README.md](references/live-realtime/README.md) |
| 画像生成 (Nano Banana)・Omni・Veo・TTS・音楽生成 (Lyria)・voice design / remixing・Genie 4 | media-generation | [references/media-generation/README.md](references/media-generation/README.md) |
| Managed Agents・Antigravity agent・Deep Research・environments・credentials・hooks | managed-agents | [references/managed-agents/README.md](references/managed-agents/README.md) |
| Batch API・Flex / Priority inference・webhooks・rate limits・pricing・エラー対処 | platform-ops | [references/platform-ops/README.md](references/platform-ops/README.md) |
| モデル一覧・世代別 what's new (Gemini Helium, Gemini Neon / Carbon / Hydrogen, Gemini 4 Argon, 3.8)・埋め込み / 音声 / 画像動画 / agent モデル | models | [references/models/README.md](references/models/README.md) |
| generateContent から Interactions への移行・SDK 移行・破壊的変更・非推奨・OpenAI 互換 | migration | [references/migration/README.md](references/migration/README.md) |
| REST エンドポイント・リクエスト / レスポンス仕様 (v1 / v1beta) を確認したい | rest-reference | [references/rest-reference/README.md](references/rest-reference/README.md) |
| 典型的な使い方を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・API キー設定・curl・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
