---
name: gcp-media-apis
description: >
  Google Cloud (GCP) のメディア API。Transcoder API (jobs / jobTemplates)・Live Stream API (channels / inputs / pools / clips / DVR)・Video Stitcher API (広告挿入 / Google Ad Manager / CDN key)、gcloud transcoder / alpha media、HLS / DASH / SCTE-35 / DRM。音声認識・翻訳は gcp-ai-apis、Media CDN は gcp-load-balancing、Dialogflow は gcp-dialogflow
user-invocable: false
---

# gcp-media-apis

Google Cloud (GCP) のメディア処理 API のスキル。収録範囲は次のとおり。

- Transcoder API: 概要・準備・quickstart（動画の transcode）・Pub/Sub 通知・アクセス制御、stream mapping・設定例（video / audio / text / mux stream）・暗号化（DRM、Secret Manager に置く鍵の形式）
- Live Stream API: 概要・準備・設定項目（複数ビットレート）・pool・ログ・SCTE ad break marker・timecode・アクセス制御・ベストプラクティス・トラブルシューティング、channel・input endpoint の作成と管理、clip・DVR session・live-to-VOD、入力のプレビュー・private pool / private services access・DRM・監視・監査ログ
- Video Stitcher API: 概要（データモデル・ad marker・manifest options・ad metadata）・ベストプラクティス・LRO・アクセス制御・トラブルシューティング、VOD source の作成・Google Ad Manager（GAM）の準備と VOD config / live config / live session・custom VOD integration・IMA DAI SDK（HTML5）・VOD リソースの後始末、ライブ配信への広告挿入の quickstart

機械生成の層として、gcloud 2 グループ（`transcoder` は GA、`media` は alpha のみ）、REST 1 API（`transcoder` v1）、メッセージスキーマ、IAM ロール・権限（`transcoder` / `livestream` / `videostitcher` / `mediaasset`）を収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **REST の機械生成は Transcoder API のみ**。Live Stream API・Video Stitcher API は Discovery document が無いため REST ページを持たない。REST の要求は各ガイドの curl 例を引く
- **`gcloud media` は alpha 専用**で、収録は `gcloud alpha media` グループ自体の NAME / SYNOPSIS の 1 件のみ（コマンド 0 件）。配下の `asset` サブグループ（Media Asset）は hidden のため収録していない。GA・beta の `gcloud media` は存在しない。Live Stream・Video Stitcher の gcloud グループは同梱 gcloud 593.0.0 に無い
- **Media Asset（`mediaasset`）は IAM のみ**。公式のガイドは無く（`media-asset/docs` は 404）、IAM ページには service agent のロール 1 件だけがある。状態は一次情報で未確認
- Transcoder の job 作成のページ（`transcoder/docs/how-to/jobs`）は分量過大のため収録していない。https://docs.cloud.google.com/transcoder/docs/how-to/jobs を参照する

## ディレクトリ構成

```text
skills/gcp-media-apis/
  SKILL.md
  references/
    gcloud/                          # 機械生成: gcloud 593.0.0 の help（2 グループ）
      README.md
      transcoder/                    # transcoder-jobs / transcoder-templates（GA）
        README.md
        transcoder-<group>.md
      media/                         # alpha media（説明のみ）
        README.md
        media.md
    rest/                            # 機械生成: Discovery 由来のメソッド表（1 API）
      README.md
      transcoder/
    rest-schemas/                    # 機械生成: メッセージスキーマ（1 API）
      README.md
      transcoder/
    iam/                             # 機械生成: IAM roles-permissions（4 ファイル）
      README.md
      livestream.md
      mediaasset.md
      transcoder.md
      videostitcher.md
    transcoder-overview-quickstart/  # 5 ページ
    transcoder-config-encryption/    # 4 ページ
    livestream-overview-config/      # 11 ページ
    livestream-channels/             # 1 ページ
    livestream-input-endpoints/      # 1 ページ
    livestream-clips-dvr-vod/        # 3 ページ
    livestream-preview-network-security/  # 6 ページ
    video-stitcher-overview-concepts/     # 11 ページ
    video-stitcher-gam-sessions/     # 6 ページ
    video-stitcher-live-quickstart/  # 1 ページ
```

手書きの 10 カテゴリが合計 49 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。`samples/` と `scripts/` は本スキルに無い。

- `references/gcloud/` のコマンド数: `transcoder` 8（`jobs` 4 / `templates` 4。GA）、`media` はグループ 1 件のみ（alpha）
- `references/rest/` `references/rest-schemas/` の API（1）: `transcoder`（Transcoder API v1。メソッド 8、スキーマ 63）
- `references/iam/` のロール数: `livestream` 4（権限索引 49 行）/ `mediaasset` 1 / `transcoder` 4（16 行）/ `videostitcher` 3（49 行）

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. gcloud コマンド → `references/gcloud/README.md` から `transcoder`（GA）を選ぶ。`media` は alpha のグループの説明のみ。Live Stream・Video Stitcher は gcloud のグループが無く（同梱 help に無い）、各ガイドの REST（curl）とクライアントライブラリの例で操作する（ガイド中の gcloud は `auth` / `services` / `compute` / `storage` / `logging` 等の周辺コマンドのみ）
3. REST（メソッド・パス・パラメータ）→ Transcoder は `references/rest/transcoder/README.md`、メッセージ型は `references/rest-schemas/transcoder/README.md`。Live Stream・Video Stitcher の REST は各ガイドの curl 例
4. IAM ロール・権限 → `references/iam/README.md` からサービス（`livestream` / `videostitcher` / `transcoder` / `mediaasset`）を選ぶ
5. 関連語（Cloud Media Services（`gcloud alpha media` の説明の語）、HLS / DASH、SCTE-35、DRM、Google Ad Manager、Media CDN）で探されたときは、マッピング表の該当カテゴリへ

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud transcoder` / `gcloud alpha media` のコマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| Transcoder API の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| Transcoder API のメッセージ型・enum（Job / JobConfig 等）を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| Transcoder・Live Stream・Video Stitcher の IAM ロール（`roles/transcoder.` / `roles/livestream.` / `roles/videostitcher.` で始まるもの）と Media Asset の service agent ロール（`roles/mediaasset.serviceAgent`）、権限一覧を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| Transcoder API の概要・準備・動画の transcode・Pub/Sub 通知・アクセス制御 | transcoder-overview-quickstart | [references/transcoder-overview-quickstart/README.md](references/transcoder-overview-quickstart/README.md) |
| Transcoder の既定の stream mapping・video / audio / text / mux stream の設定例と推奨 ladder・暗号化（DRM、Secret Manager の鍵の形式、job config の `encryptions`） | transcoder-config-encryption | [references/transcoder-config-encryption/README.md](references/transcoder-config-encryption/README.md) |
| Live Stream API の概要・準備・設定項目（IP allowlist・複数音声トラック・字幕・sprite sheet）・複数ビットレート・pool・platform log・SCTE-35 ad break marker・アクセス制御・ベストプラクティス・timecode・トラブルシューティング | livestream-overview-config | [references/livestream-overview-config/README.md](references/livestream-overview-config/README.md) |
| Live Stream の channel を作成（HLS・H.265）・取得・更新・開始 / 停止・一覧・削除したい | livestream-channels | [references/livestream-channels/README.md](references/livestream-channels/README.md) |
| Live Stream の input endpoint（RTMP_PUSH）を作成・取得・更新・一覧・削除したい | livestream-input-endpoints | [references/livestream-input-endpoints/README.md](references/livestream-input-endpoints/README.md) |
| Live Stream の channel clip・DVR session・ライブ配信からの VOD clip（live-to-VOD） | livestream-clips-dvr-vod | [references/livestream-clips-dvr-vod/README.md](references/livestream-clips-dvr-vod/README.md) |
| Live Stream の入力のプレビュー・private pool・private services access・DRM の protocol reference（`EncryptionConfig` 等）・Cloud Monitoring の指標・監査ログ | livestream-preview-network-security | [references/livestream-preview-network-security/README.md](references/livestream-preview-network-security/README.md) |
| Video Stitcher API の概要・ad marker・manifest options・ad metadata・VOD source ファイルの作成・ベストプラクティス（CDN key・Media CDN）・LRO・アクセス制御・トラブルシューティング・GAM 利用の準備・VOD config（`gamVodConfig`） | video-stitcher-overview-concepts | [references/video-stitcher-overview-concepts/README.md](references/video-stitcher-overview-concepts/README.md) |
| Google Ad Manager の live config / live session・custom VOD integration（IMA DAI SDK なし）・IMA DAI SDK（HTML5）・クライアントアプリの準備・VOD リソース（CDN key・VOD config）の後始末 | video-stitcher-gam-sessions | [references/video-stitcher-gam-sessions/README.md](references/video-stitcher-gam-sessions/README.md) |
| ライブ配信への広告挿入を CDN key・slate・live config・live session の順に試したい（quickstart） | video-stitcher-live-quickstart | [references/video-stitcher-live-quickstart/README.md](references/video-stitcher-live-quickstart/README.md) |

## 他スキルとの使い分け

同じ AI API ファミリーの 3 スキル:

- `gcp-ai-apis` — Speech-to-Text・Text-to-Speech・Cloud Translation・Natural Language・Vision・Video Intelligence・Document AI・Agent Platform Vision（旧 Vertex AI Vision）・AI Commerce Search（旧 Vertex AI Search for commerce / Retail Search。Retail API）・Recommendations AI・Cloud Talent Solution。動画の内容解析（Video Intelligence）は本スキルではなくこちら。gcloud `ml` もこちら
- `gcp-dialogflow` — Dialogflow CX / ES と Agent Assist（`gcloud alpha dialogflow`・REST / IAM `dialogflow`）
- `gcp-sdp-fraud-defense` — Sensitive Data Protection（旧 Cloud DLP）と Google Cloud Fraud Defense（旧 reCAPTCHA Enterprise）

関連スキル:

- `gcp-load-balancing` — Media CDN・Cloud CDN の本体。本スキルで Media CDN が出るページ（Video Stitcher の CDN key・署名付きリクエスト、Live Stream・Transcoder の出力の配信。`video-stitcher-overview-concepts/best-practices.md` 等）は、Media CDN 側の設定を持たない
- `gcp-storage` — Cloud Storage の本体（Transcoder・Live Stream の入出力バケットの扱いは各ガイドの範囲のみ）
- `gcp-messaging-workflows` — Pub/Sub（Transcoder の job 通知は本スキルの `create-pub-sub.md` に手順があり、Pub/Sub 本体はこちら）
- `gcp-security` — Secret Manager（DRM の暗号化キーの保管先。本スキルは secret の形式と登録手順まで）・VPC Service Controls（Live Stream の pool の要点は本スキル）・KMS / CMEK・Cloud Armor の本体
- `gcp-observability` — Cloud Logging / Monitoring の本体（Live Stream のログ・指標・監査ログの要点は本スキル）
- `gcp-networking` — VPC・private services access の本体（Live Stream の private pool 設定は本スキル）
- `gcp-gemini-enterprise-cx` — CX Agent Studio・CCAI Platform・Customer Experience Insights（メディア API とは無関係）
- `gcp-agent-platform` / `gcp-agent-platform-ml` / `gcp-agent-search` / `google-gemini-api` — Gemini・`aiplatform`・custom training などの ML 運用・Discovery Engine・Gemini Developer API
- `gcp-bigquery` / `gcp-knowledge-catalog` — データ分析・メタデータ管理
- `gcp-foundation` — IAM 全般・サービスアカウント・ADC・クォータ全般
- `gcp-client-libraries` — クライアントライブラリ共通パターン（Python / Node.js / Rust）
- `gcp-cli` — gcloud のインストール・認証
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `gcp-architecture` — アーキテクチャ ガイド

本スキルに置く機械生成: gcloud `transcoder`（GA）・`media`（alpha）、REST `transcoder`（v1）、IAM `transcoder` / `livestream` / `videostitcher` / `mediaasset`。置かないもの: `aiplatform`（`gcp-agent-platform`）・Discovery Engine（`gcp-agent-search`）・`dialogflow`（`gcp-dialogflow`）。

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- Transcoder の job 作成のページ（`transcoder/docs/how-to/jobs`、約 4,700 行）。分量過大のため収録しておらず、導線は https://docs.cloud.google.com/transcoder/docs/how-to/jobs。job 設定の要点は `transcoder-config-encryption/` と REST・スキーマの機械生成で補う
- Live Stream API・Video Stitcher API の REST ページ・スキーマ（Discovery document が無い）
- 料金・クォータ・SLA・release notes・ナビのリンク集・版別の表
- 収録しない言語タブ（C++ / C# / Go / Java / PHP / Ruby）のコード。ページの Notes に省略した形式を記載
- Console の操作手順の細部
- Immersive Stream for XR（`stream`）。公式 docs が無く（404 / リダイレクト）、現行の Services Summary にも無いため対象外
- Media Asset のガイド（公式 docs が無い）。IAM ページのみ

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-28（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14 / 2026-12-23（IAM roles-permissions。各 IAM ページの Notes に記載）
- gcloud は 593.0.0 の help（`transcoder` は GA、`media` は `gcloud alpha media` のみ）、REST は `google-api-python-client` v2.202.0 同梱の Discovery document（commit `ff24987`。`transcoder` v1）
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、`references/iam/` の取得日は 2026-11-14（`mediaasset` / `transcoder` / `videostitcher`）と 2026-12-23（`livestream`）が混在する（gcloud は全ページ 593.0.0、REST・スキーマは全ページ google-api-python-client v2.202.0）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- 状態（2026-11-28 確認）: Live Stream API・Video Stitcher API は製品全体の廃止告知なし（Live Stream API の release notes に廃止の項目なし、Video Stitcher API は現行の Services Summary に掲載）。Media Asset は状態未確認（docs が 404、Services Summary に無く、告知も見つからない）。ページの preview / Pre-GA の表記は原文のまま
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 10 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に `Corrected from the official docs:` または `Adapted from the official docs:` として元の記述を残す。公式のプレースホルダーは原文のまま残している
- 課金される操作（transcode job・ライブ channel の起動）は使い捨てのプロジェクトで試し、使い終えた channel・input・job template は削除する
- 新しいメソッド・フィールド・機能は公式 reference で確認する
