---
name: anthropic-api-core
description: >
  Claude API (platform.claude.com) Messages API (anthropic-version 2026-10-21、temperature/top_p/top_k削除、Fable 5.2)。
  streaming(SSE),thinking(adaptive)/preserved thinking/effort,prompt caching,context editing,
  compaction(on-demand/threshold),structured outputs,Message Batches,token counting,vision/PDF,Files API,
  citations,embeddings(Voyage AI),errors,rate limits,beta headers,Bedrock/Vertex AI/Foundry
user-invocable: false
---

# anthropic-api-core

Claude API (platform.claude.com) — Messages API を中心としたテキスト生成・ストリーミング・thinking・
prompt caching・structured outputs・Message Batches・vision/PDF・Files API をカバーする公式リファレンス。
エラーコード・レート制限・beta ヘッダー、Amazon Bedrock / Google Cloud Vertex AI / Microsoft Foundry / Claude Platform on AWS
経由でのアクセス方法を含む。

Tool use・Agent Skills (SKILL.md)・MCP connector は `anthropic-api-tools-mcp`、Claude Code 本体は `anthropic-claude-code`、
Agent SDK は `anthropic-agent-sdk` を参照（本スキルは Claude API 本体の呼び出し方を担当）。

対象: platform.claude.com Markdown twins の取得日 2026-10-16（URL にバージョンが無いため取得日を pin とする）。2026-12-10 に release notes（〜2026-12-09）と照合し、Claude Fable 5.2 / Mythos 5.2 の追加（2026-11-09）、fast mode の対象モデル変更（Opus 4.8 は 2026-11-30 に削除）、message threads（beta）、per-message effort（beta）、text watermark、Claude Models on Google Cloud (Anthropic managed)、API version 2026-10-21 移行ガイド、Messages API の最大リクエストサイズ 128 MB、SDK のエラーコード、`scripts/setup.md` の SDK / CLI バージョンを反映した。`scripts/` の `setup.md` / `headers.md` と `curl-endpoints.md` の files エンドポイントは 2026-10-17 に再確認。API version `2026-10-21`（`anthropic-version` ヘッダー、`temperature` / `top_p` / `top_k` 削除）は 2026-11-14 に api/versioning・api/migration-2026-10-21・api/messages/create・api/models/list で確認し、`api-basics/versioning.md` と `endpoints/` ほか該当ページ・`samples/` `scripts/` のヘッダーに反映（残りのページは 2026-10-16 時点）。

2026-12-23 の追従: Claude Opus 5.6 / Sonnet 5.6、Resumable Messages（beta）、後続モデルの構造化出力（`schema_enforcement_failed`）、thinking titles（beta）、拒否とフォールバックの現行仕様、caching-context・platforms の該当ページ、`samples/` `scripts/` のコード例を公式の `.md` と照合して反映した。再確認したページは `last verified` / retrieved が 2026-12-23。

未追従の範囲: 全ページを再確認してはいない（`last verified` が古いページはその日付時点の内容）。旧モデル ID の例だけが残るページ、structured outputs / thinking / refusals-and-fallback / preserved-thinking の下位ページの多く、api リファレンスのクラウド別 curl 例と認証ヘッダーの表記差、Claude Models on Google Cloud (Anthropic managed) の Feature support 全項目、async tools（`anthropic-api-tools-mcp` の担当）は未収録。SDK のコード例は未実行。

## ディレクトリ構成

```text
skills/anthropic-api-core/
  SKILL.md
  references/
    getting-started/
      README.md
      get-started.md
      get-api-key.md
      intro.md
    api-basics/
      README.md
      beta-headers.md
      beta.md
      claude-platform-on-aws-iam-actions.md
      errors.md
      ip-addresses.md
      overview.md
      rate-limits.md
      service-tiers.md
      supported-regions.md
      versioning.md
      migration-2026-10-21.md
    messages/
      README.md
      batch-processing.md
      citations.md
      embeddings.md
      fallback-credit.md
      fast-mode.md
      files.md
      handling-stop-reasons.md
      message-threads.md
      mid-conversation-system-messages.md
      multilingual-support.md
      overview.md
      pdf-support.md
      refusals-and-fallback.md
      resumable-messages.md
      resumable-messages-responses.md
      search-results.md
      streaming.md
      structured-outputs.md
      structured-outputs-later-models.md
      task-budgets.md
      text-watermark.md
      token-counting.md
      vision-coordinates.md
      vision.md
      working-with-messages.md
    thinking/
      README.md
      effort.md
      effort-per-message.md
      extended-thinking.md
      mid-conversation-effort-example.md
      preserved-thinking.md
      thinking-steering-and-cost.md
      thinking-titles.md
      thinking-tool-workflows.md
      thinking-troubleshooting.md
      thinking.md
    caching-context/
      README.md
      cache-diagnostics.md
      compaction.md
      compaction-background.md
      compaction-keep-recent-turns.md
      compaction-on-demand.md
      compaction-threshold.md
      compaction-thinking-blocks.md
      context-editing.md
      context-windows.md
      prompt-caching.md
    endpoints/
      README.md
      batches-cancel.md
      batches-create.md
      batches-delete.md
      batches-list.md
      batches-results.md
      batches-retrieve.md
      completions-create.md
      files-delete.md
      files-download.md
      files-list.md
      files-retrieve_metadata.md
      files-upload.md
      messages-count_tokens.md
      messages-create.md
      models-list.md
      models-retrieve.md
    platforms/
      README.md
      claude-in-amazon-bedrock.md
      claude-in-microsoft-foundry.md
      claude-models-on-google-cloud-anthropic-managed.md
      claude-on-amazon-bedrock-legacy.md
      claude-on-vertex-ai.md
      claude-platform-on-aws.md
  samples/
    README.md
    basic-message.md
    streaming.md
    extended-thinking.md
    batch-processing.md
    prompt-caching.md
    structured-outputs.md
    vision-pdf.md
    token-counting.md
    compaction-on-demand.md
  scripts/
    README.md
    setup.md
    curl-endpoints.md
    headers.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md`（`samples/` `scripts/` は直下の README.md）を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| API キー取得・最初の API 呼び出し・Messages API と Managed Agents の使い分けを知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| エラーコード・レート制限・beta ヘッダー（`anthropic-beta`）・API バージョン（`anthropic-version`、2026-10-21 移行ガイド）・service tiers・対応リージョンを知りたい | api-basics | [references/api-basics/README.md](references/api-basics/README.md) |
| Messages API でテキストを生成する・ストリーミング（SSE）・vision/PDF・citations・search results・embeddings・stop reasons を扱いたい | messages | [references/messages/README.md](references/messages/README.md) |
| 中断した応答の再開（Resumable Messages, beta, `resumption`）・後続モデルの構造化出力（`schema_enforcement_failed`） | messages | [references/messages/README.md](references/messages/README.md) |
| 構造化出力（`output_config.format`）・Message Batches・Files API (GA)・fast mode・message threads（beta）・text watermark・task budgets・多言語対応を知りたい | messages | [references/messages/README.md](references/messages/README.md) |
| 思考（adaptive thinking / `effort`）・レガシー extended thinking（固定 `budget_tokens`）・preserved thinking（`block_binding.prefix_mismatch_behavior`, `input_transformations`）・`display: "updates"`・per-message effort（beta）・thinking titles（`display: "titles"`, beta）・思考のツール連携やトラブルシューティングを知りたい | thinking | [references/thinking/README.md](references/thinking/README.md) |
| prompt caching（`cache_control`）・context editing・compaction on demand（`compaction` param, compact-2026-09-04）/ 閾値 compaction（compact_20260112）・直近ターン保持・バックグラウンド compaction・context windows・cache diagnostics を扱いたい | caching-context | [references/caching-context/README.md](references/caching-context/README.md) |
| Messages / Batches / Files / Models の各エンドポイントのリクエスト・レスポンス仕様（curl 相当）を確認したい | endpoints | [references/endpoints/README.md](references/endpoints/README.md) |
| Amazon Bedrock / Google Cloud Vertex AI / Microsoft Foundry / Claude Platform on AWS / Claude Models on Google Cloud (Anthropic managed) 経由で Claude API を呼びたい | platforms | [references/platforms/README.md](references/platforms/README.md) |
| 典型的な使い方を知りたい（基本呼び出し, streaming, thinking, batches, prompt caching, structured outputs, vision/PDF, token counting, compaction on demand） | samples | [samples/README.md](samples/README.md) |
| API キー設定・SDK/CLI インストール・curl でのエンドポイント呼び出し・ヘッダー指定例を知りたい | scripts | [scripts/README.md](scripts/README.md) |
