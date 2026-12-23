---
name: xai-grok-api
description: >
  xAI Grok API (api.x.ai、grok-4.7、xai-sdk / OpenAI 互換) のリファレンス。
  Responses API / Chat Completions, function calling, web search / X search, code execution,
  structured outputs, reasoning_effort, Files / Collections, Batch API, prompt caching,
  Imagine (画像・動画生成), 音声 (TTS / STT / speech-to-speech), Management API, @grok/sdk (TypeScript)。
  Groq とは別。
user-invocable: false
---

# xai-grok-api

xAI の Grok API（API ホスト `api.x.ai`、ドキュメント `docs.grok.com`）のリファレンス。
Responses API によるテキスト生成・reasoning・streaming・structured outputs、function calling と組み込みサーバーサイドツール（web search・X search・code execution・collections search・remote MCP・image generation）、Files / Collections、Batch API・prompt caching・mTLS・regional endpoints などの高度な利用、Imagine（画像・動画の生成と編集）と音声（Speech to Speech・TTS・STT・Custom Voices）、`@grok/sdk`（TypeScript SDK）、REST API リファレンス（Management API を含む）、料金・レート制限・リリースノートを収録する。

注意: Groq（別社の推論サービス）とは綴りが似ているが別物。本スキルは xAI の Grok API のみを扱う。

## 対象バージョン

- 出典: `docs.grok.com` の `.md` twin（references / scripts は `/developers/**`、samples は `/cookbook/examples/**`）。URL に版が無いため取得日 2026-12-07 で pin（2026-12-23 に `rate-limits` と `release-notes` を再取得して Ramp limits を反映。他のページは再取得による全文照合をしていない）。`source:` は `https://docs.grok.com/<path>` 形式
- 現行のフラッグシップモデルは `grok-4.7`（`references/getting-started/models.md`・`grok-4-7.md` による。同ページに `grok-4.6` / `grok-4.5` / `grok-4.3` / `grok-4.20-*` の価格行もある）
- テキスト生成は Responses API（`POST /v1/responses`）が推奨で、Chat Completions は legacy（`references/text/chat-completions-legacy.md`）
- `@grok/sdk` は pre-1.0 の experimental で、リファレンス側に具体的なバージョン番号の記載は無い（`references/sdk/overview.md` は exact version の pin を推奨）。Python の `xai-sdk` も同様に版数の記載は無い（`scripts/install-and-auth.md` にインストールコマンドのみ）。`references/sdk/` は `@grok/sdk` のみを扱う
- モデル退役の移行: `references/getting-started/migration-may-15-retirement.md`、`migration-imagine-image-quality-nov-2.md`。リリースノートは `release-notes.md`（2024-11 から 2026-12 まで）
- cookbook（`docs.grok.com/cookbook/**`）: examples 28 件のうち 17 件を `samples/` に収録（コマンドは公式 cookbook リポジトリ xai-cookbook のパスが前提）。未収録は索引ページと examples 11 件（`article-to-read-along` / `company-to-call-brief` / `meeting-to-action-items` / `photo-to-talking-character` / `podcast-from-a-link` / `screenshot-to-component` / `storyboard-to-film` / `video-dubbing` / `voice-agent-mobile` / `voice-agent-webrtc` / `x-sentiment-tracker`）。`voice-agent-mobile` は本文にコードが無い（iOS / Android アプリのフォルダーへのリンクのみ）、他の 10 件は samples の選定で外した

- 接続先: 2026-12-23 時点の公式の例は `api.grok.com` / `us.api.grok.com` / `mtls.api.grok.com`、docs MCP は `docs.grok.com/api/mcp` に変わっている。切替の告知（切替日・旧ホストの扱い）はリリースノートに見当たらないため、本スキルは `api.x.ai` / `docs.x.ai` のまま置き換えていない。該当ページの `## Notes` に出典付きで記載

## 他スキルとの使い分け

- `xai-grok-build` — Grok Build（コーディングエージェント、`grok` CLI、Agents Window）。Grok Build CLI のインストーラーと `grok mcp add` はこちら。本スキルは API を直接呼ぶ側のみを扱う
- `openai-api-core` — OpenAI の生の API（Responses API / structured outputs / streaming / 公式 SDK）。Grok API は OpenAI 互換のため `base_url` を `https://api.x.ai/v1` にして OpenAI SDK から呼べるが、パラメータの対応・差分は本スキルの `references/text/comparison.md` と該当ページに従う
- `anthropic-api-core` — Anthropic の Messages API。Grok API にも Anthropic 互換エンドポイント（`POST /v1/messages`）があり `references/rest-api/` に収録するが、Claude 側の仕様は別スキル
- `google-gemini-api` — Gemini Developer API と Google GenAI SDK。別プロバイダーの API
- `vercel-ai-sdk` — `@ai-sdk/xai` アダプターを含む AI SDK 本体。本スキルは Grok API 自体を扱い、AI SDK 経由の呼び出しは `references/getting-started/community-integrations.md` の紹介にとどまる
- `openai-realtime-audio` — OpenAI の Realtime API・STT / TTS。Grok の音声 API（`wss://api.x.ai/v1/realtime`、`/v1/tts`、`/v1/stt`）は別のサービスで、本スキルの `references/media/` と `references/rest-api/` が担当
- `mcp-spec` — MCP プロトコル仕様そのもの。本スキルは Grok API の remote MCP ツールと docs MCP サーバー（`docs.x.ai/api/mcp`）の使い方のみ

## ディレクトリ構成

```text
skills/xai-grok-api/
  SKILL.md
  references/
    getting-started/              # 20 ページ: overview, quickstart, models, grok-4-7, pricing, rate-limits, cost-tracking, debugging, docs-mcp, Vertex AI / Foundry, FAQ, release-notes, 退役移行
      README.md
    text/                         # 16 ページ: generate-text, conversation-state, reasoning, streaming, structured-outputs, multi-agent, comparison, chat-completions-legacy, chat-with-files ほか
      README.md
    tools/                        # 15 ページ: function-calling, web-search, x-search, code-execution, collections-search, remote-mcp, image-generation, citations ほか
      README.md
    files-collections/            # 18 ページ: Files API (upload / list / content / public URLs) と Collections (管理 / documents / 検索 / metadata filters)
      README.md
    sdk/                          # 28 ページ: @grok/sdk (TypeScript SDK) の設定・streaming・tools・images / videos・files・batch・voice・tokenizer・account
      README.md
    advanced/                     # 20 ページ: Batch API, context compaction, deferred completions, mTLS, priority processing, prompt caching, regional endpoints, WebSocket mode ほか
      README.md
    media/                        # 25 ページ: image 理解 / 生成 / 編集、video 生成 / 編集 / 延長、Files 連携、Voice (Speech to Speech / TTS / STT / Custom voices)
      README.md
    rest-api/                     # 99 ページ: Responses / Chat Completions / images / videos / batches / models / realtime / tts / stt / files / collections / Management API (auth / billing / audit)
      README.md
  samples/                        # 17 ファイル
    README.md
    prompt-caching.md
    reasoning-effort-evals.md
    refund-agent-human-approval.md
    prompt-injection-defenses.md
    database-over-mcp.md
    reviews-to-themes.md
    docs-to-cited-answers.md
    csv-to-answers.md
    x-post-fact-check.md
    receipts-to-spreadsheet.md
    live-interpreter.md
    photo-to-time-lapse.md
    topics-to-morning-briefing.md
    bug-report-to-fix.md
    product-video-ad.md
    voice-agent-web.md
    voice-agent-phone.md
  scripts/                        # 9 ファイル
    README.md
    install-and-auth.md
    curl-quickstart.md
    endpoints.md
    models-and-usage.md
    files.md
    collections.md
    batch.md
    management-api.md
    docs-mcp.md
```

各カテゴリの個別ページ一覧は各 `README.md` の索引表を参照する。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 動く例は `samples/README.md`、実行コマンドは `scripts/README.md` から引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 最初のリクエスト・モデル一覧と ID・料金・レート制限・コスト追跡を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| エラーコードの原因・リリースノート・モデル退役の移行・Vertex AI / Microsoft Foundry 経由の利用・セキュリティ・請求・チーム管理・アカウントの FAQ を確認したい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Responses API でテキストを生成したい・会話状態・reasoning_effort・streaming を使いたい | text | [references/text/README.md](references/text/README.md) |
| structured outputs (JSON Schema)・multi agent・Chat Completions からの移行・ファイル付きチャットを使いたい | text | [references/text/README.md](references/text/README.md) |
| function calling のスキーマ・tool_choice・並列呼び出しを書きたい | tools | [references/tools/README.md](references/tools/README.md) |
| web search / X search / code execution / collections search / remote MCP / image generation ツールと citations を使いたい | tools | [references/tools/README.md](references/tools/README.md) |
| ファイルのアップロード・一覧・取得・削除・public URL・TTL を扱いたい | files-collections | [references/files-collections/README.md](references/files-collections/README.md) |
| Collections の作成・ドキュメント追加・検索・metadata filters (AIP-160) を使いたい | files-collections | [references/files-collections/README.md](references/files-collections/README.md) |
| `@grok/sdk` のクライアント設定・streaming・tools・structured outputs・batch・voice を TypeScript で書きたい | sdk | [references/sdk/README.md](references/sdk/README.md) |
| Batch API・prompt caching・context compaction・deferred completions・priority processing を使いたい | advanced | [references/advanced/README.md](references/advanced/README.md) |
| mTLS・regional endpoints・WebSocket mode・watermarking・reasoning / tool call ID のトラブルシュートを確認したい | advanced | [references/advanced/README.md](references/advanced/README.md) |
| 画像の理解・生成・編集 (Imagine) を行いたい | media | [references/media/README.md](references/media/README.md) |
| 動画の生成・image-to-video・編集・延長を行いたい | media | [references/media/README.md](references/media/README.md) |
| 音声 (Speech to Speech・TTS・STT・Custom voices・ephemeral tokens・SIP) を扱いたい | media | [references/media/README.md](references/media/README.md) |
| エンドポイントのパス・パラメータ・レスポンスを引きたい (`/v1/responses` ほか) | rest-api | [references/rest-api/README.md](references/rest-api/README.md) |
| Management API (API keys・ACL・usage・billing・audit logs) を呼びたい | rest-api | [references/rest-api/README.md](references/rest-api/README.md) |
| 典型的な使い方 (cached answers・fact-check・voice agent・batch・MCP 連携など) を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・認証・curl・Files / Collections / Batch / Management API のコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
