---
name: meta-model-api
description: >
  Meta Model API (api.meta.ai/v1、Muse Spark / Ember / Image / Video / Voice、SAM 3.1) を OpenAI SDK の Chat Completions / Responses API のリファレンス。
  streaming、tool calling、構造化出力、reasoning_effort、prompt_cache_key、web_search、vision、input_tokens、Files / input_file、画像生成・編集、動画生成 (reference_images / previous_video)、SAM 分割、文字起こし、リアルタイム音声 (LiveKit / Pipecat)、エラー再試行。
  公式 cookbook の例の項目だけ。Muse Code CLI・OpenAI API とは別。
user-invocable: false
---

# Meta Model API

`https://api.meta.ai/v1` へ直接送る要求の「使い方リファレンス」。

**全項目を引ける API リファレンスではない。** 公式 cookbook と公式ワークショップの例に出た項目だけを載せる。引数・応答項目・イベント・エラー型の一覧は網羅していない。載っていない機能は「出典に無い」のであって、非対応とは限らない。

## 対象バージョンと pin

タグと release が無いため commit で固定する（取得日 2026-12-23）。料金・レート上限・モデル ID は変わりやすく、pin 時点の記述。

| 出典 | commit |
| --- | --- |
| `meta-models/meta-model-cookbook` | `a734562c09ab810319e6d0f8eb132d208de42923` |
| `meta-models/legal-agent-workshop`（`list-models`・`document-input`・`agent-loop` の 3 ページ） | `0e32178548680a2ec8c78b883c1d501afc33cdef` |

## ディレクトリツリー

```text
meta-model-api/
  SKILL.md
  LICENSE.md
  references/
    getting-started/    README + 7 ページ
    chat-completions/   README + 8 ページ
    responses/          README + 7 ページ
    files/              README + 2 ページ
    images/             README + 6 ページ
    videos/             README + 3 ページ
    sam/                README + 2 ページ
    speech-to-text/     README + 3 ページ
    realtime-voice/     README + 8 ページ
  samples/              README + 5 例
  scripts/              README + 4 ページ
```

## 探索手順

1. 下の表でカテゴリを選ぶ
2. そのカテゴリの `README.md` でページを選ぶ
3. ページを読む。出典間で条件が違う点は各ページの `## Notes` にある

## タスク → カテゴリ → README

| タスク | カテゴリ | README |
| --- | --- | --- |
| 認証、base URL、モデル ID、OpenAI との違い、エラー再試行、レートヘッダー、OpenCode の provider 設定、モデル一覧 | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| Chat Completions の基本、streaming、tool calling、構造化出力、prompt caching、`reasoning_effort`、画像入力、長文脈 | chat-completions | [references/chat-completions/README.md](references/chat-completions/README.md) |
| Responses API の状態管理、streaming、Web 検索、function tool、reasoning の再送、入力トークン計数、エージェントループ | responses | [references/responses/README.md](references/responses/README.md) |
| ファイルのアップロード、PDF・文書の入力 | files | [references/files/README.md](references/files/README.md) |
| 画像の生成・編集（`/v1/images/*` と Responses API）、参照画像、サイズ、連作、Web 検索に基づく生成 | images | [references/images/README.md](references/images/README.md) |
| 動画の生成（ジョブ作成・ポーリング・ダウンロード）、参照画像・キーフレーム、続きの生成 | videos | [references/videos/README.md](references/videos/README.md) |
| 画像・動画から名詞句で対象を切り出す（SAM、box / mask / track） | sam | [references/sam/README.md](references/sam/README.md) |
| 音声の文字起こし（WebSocket / HTTP）、話者分離、発話区間の検出、上限 | speech-to-text | [references/speech-to-text/README.md](references/speech-to-text/README.md) |
| 音声対話のセッション、割り込み、開発者ノート、サーバー側・クライアント側の委譲、ブラウザー向けリレー、LiveKit / Pipecat | realtime-voice | [references/realtime-voice/README.md](references/realtime-voice/README.md) |
| 写真ライブラリの検索、JSON schema による計画、画像内の位置指定、キャラクターシートからの動画、カメラを見る音声アシスタント | samples | [samples/README.md](samples/README.md) |
| cookbook の取得、install、レシピの実行コマンド | scripts | [scripts/README.md](scripts/README.md) |

## 対象外

次は出典に無い（提供の有無は未確認）。

- Messages（Anthropic 互換）
- 動画の理解（テキストでの回答）
- Chat Completions / Responses への音声入力、単体の音声合成
- Containers / code execution、組み込みの computer use、Responses の MCP ツール
- batch、embeddings、moderation、fine-tuning、background
- 料金表、全項目のスキーマ、レスポンスの取得・取消・削除、ファイルの一覧・取得・削除・保存期限
- 動画の一覧・取消・削除
- 文字起こしの対応言語の一覧（25 言語とだけ記載）、リアルタイム音声のイベントと声の全一覧

SAM の parser パッケージ（`meta_sam_parser` / `@meta-sam/parser`）は SAM License で、出典の MIT とは別ライセンスのため、API を解説しない。

## 他スキルとの使い分け

| 対象 | スキル |
| --- | --- |
| `muse` CLI、`muse exec`、Muse Code の SDK | `meta-muse-code` |
| OpenAI の API（SDK は同じで接続先が違う） | `openai-api-core` |
| OpenAI の画像・動画、Realtime（似た端点名でも要求の形が違う） | `openai-images-video` / `openai-realtime-audio` |
| OpenCode 本体の設定 | `opencode-usage` |

## 出典・ライセンス

出典は MIT ライセンス。改変の内容と全文は [LICENSE.md](LICENSE.md)。各ページの `## Notes` に出典ファイルと commit を記す。
