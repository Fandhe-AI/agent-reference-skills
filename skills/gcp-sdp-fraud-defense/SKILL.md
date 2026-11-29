---
name: gcp-sdp-fraud-defense
description: >
  Google Cloud (GCP) の Sensitive Data Protection（旧 Cloud DLP）と Google Cloud Fraud Defense（旧 reCAPTCHA Enterprise）。DLP API・infoType・inspect / de-identify・job trigger・data profile・k-map、reCAPTCHA keys・assessment・account defender・WAF、gcloud dlp / recaptcha。Cloud Armor・KMS は gcp-security、SCC・Model Armor は gcp-security-compliance
user-invocable: false
---

# gcp-sdp-fraud-defense

Google Cloud (GCP) の Sensitive Data Protection（旧 Cloud Data Loss Prevention / Cloud DLP）と Google Cloud Fraud Defense（旧 reCAPTCHA Enterprise）のスキル。収録範囲は次のとおり。

分割投入中: 以下の収録範囲と機械生成の層は完成形の内容。分割投入中のため、未投入のカテゴリ（一覧は「タスク → カテゴリ マッピング」の表の直後。gcloud のグループ単位の未投入分もそこに載せる）は後続 PR で追加する。現時点で収録済みのカテゴリは下記のツリーとマッピング表のもの。未投入の機能は、投入までは公式ドキュメント（https://docs.cloud.google.com/ ）を引く。

- Sensitive Data Protection: 概要・メソッドの種類・infoType・likelihood・infoType リファレンス（説明・カテゴリと提供地域・機微度スコア）、テキスト / 構造化テキストの検査・対応ファイル形式・テンプレートの概念と inspection template の作成、custom infoType（regex・hotword による likelihood の調整・テーブル列）
- 匿名化: 匿名化を使う場面と infoType detector の指定・テキスト / 画像の redaction の概念・仮名化・date shifting・bucketing・transformation details テーブル・Cloud KMS の wrapped key、DLP API での匿名化（`deidentify-sensitive-data`）、Cloud Storage のデータの匿名化コピー、テキストの redaction（`redacting-sensitive-data`）
- スキャン: job trigger の概念と作成（`creating-job-triggers`）、定期スキャン、hybrid job、action、findings の照会
- discovery: data profile（プロジェクト単位の設定・管理・分析・トラブルシューティング・機微度 / リスクの算出）、discovery action、data profile の SCC への送信、Knowledge Catalog aspect、機微度に基づくアクセス制御、secrets discovery、BigQuery、VPC Service Controls
- 再識別リスク分析（概念は k-anonymity・l-diversity・k-map・δ-presence、計算は k-map・δ-presence、k-anonymity の可視化）、IAM・サービスエージェント・コストのベストプラクティス
- Google Cloud Fraud Defense（reCAPTCHA）: 概要・tier・導入手順・環境準備・キーの種類と作成 / 管理・Web / Android / iOS の組み込み・移行（reCAPTCHA Classic から・`v1beta1` → `v1`）・旧用語の対応、assessment の作成 / 解釈 / annotation・action・旧 SiteVerify による検証・追加シグナル・キーの label・challenge の種類・アクセス制御、account defender・パスワード漏えい検査・WAF 連携

機械生成の層として、gcloud 2 グループ（`dlp` / `recaptcha`）、REST 2 API（`dlp` v2 / `recaptchaenterprise` v1）、メッセージスキーマ、IAM ロール・権限（`dlp` / `recaptchaenterprise`）を収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 名称

- **Google Cloud Fraud Defense**（旧 reCAPTCHA Enterprise）: Services Summary は "Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise)"、release notes は "reCAPTCHA is part of Google Cloud Fraud Defense"。API は `recaptchaenterprise.googleapis.com`、gcloud は `gcloud recaptcha`、ロールは `roles/recaptchaenterprise.*` のまま。ガイドの本文には reCAPTCHA の呼称も残る
- **Sensitive Data Protection**（旧 Cloud DLP）: API は `dlp.googleapis.com`、gcloud は `gcloud alpha dlp`、ロールは `roles/dlp.*`、SDK は `google-cloud-dlp` のまま

## 非推奨・終了（原文のまま、範囲を限る）

出典は各ページの Notes と公式の非推奨ページ（取得 2026-11-28）。Mobile SDK の表（https://docs.cloud.google.com/recaptcha/docs/deprecation-policy-mobile）は本スキルに収録していない。

- **reCAPTCHA の `v1beta1` エンドポイントと旧 Mobile SDK のみ**: 「The `v1beta1` endpoint was deprecated on August 31, 2025.」「Starting June 2026, the `v1beta1` endpoint will be progressively shut down.」（https://docs.cloud.google.com/recaptcha/docs/migration-v1）。Mobile SDK は 18.1 以前・17.x・16.x が 2026 年 Q2、SafetyNet reCAPTCHA が 2025 年 Q3 に終了、18.2〜18.6 は非推奨（終了は 2027 年 Q1〜2028 年 Q1、deprecation-policy-mobile の表）。`v1` API は継続しており、製品は改称されたのであって終了ではない
- **Sensitive Data Protection の Data Catalog 連携 2 機能のみ**: 「Send inspection results from Sensitive Data Protection to Data Catalog」と「Tag tables in Knowledge Catalog based on insights from data profiles」は 2025-02-03 に非推奨、2025-09-30 に終了（https://docs.cloud.google.com/sensitive-data-protection/docs/deprecations）。後継は Knowledge Catalog への送信と aspect（`sdp-discovery-actions-integrations`）。Sensitive Data Protection 自体は継続

## ディレクトリ構成

```text
skills/gcp-sdp-fraud-defense/
  SKILL.md
  references/
    gcloud/                          # 機械生成: gcloud 593.0.0 の help（2 グループ）
      README.md
      dlp/                           # dlp-datasources / images / job-triggers / jobs / text（alpha のみ）
        README.md
        dlp-<group>.md
      recaptcha/                     # recaptcha-firewall-policies / keys / policies
        README.md
        recaptcha-<group>.md
    rest/                            # 機械生成: Discovery 由来のメソッド表（2 API）
      README.md
      dlp/                           # dlp-1 / dlp-2
      recaptchaenterprise/
    rest-schemas/                    # 機械生成: メッセージスキーマ（2 API）（分割投入中: 収録済みは dlp）
      README.md
      dlp/                           # dlp-1 ... dlp-3、分割投入中（2 / 3 ページ。収録済みは README 掲載分のみ）
    iam/                             # 機械生成: IAM roles-permissions（6 ファイル）
      README.md
      dlp-1.md ... dlp-5.md
      recaptchaenterprise.md
    sdp-overview-infotypes/          # 8 ページ
    sdp-inspection-templates/        # 6 ページ
    sdp-custom-infotypes/            # 4 ページ
    sdp-deidentification-concepts/   # 8 ページ
    sdp-deidentify-content/          # 1 ページ
    sdp-deidentify-storage/          # 4 ページ
    sdp-scan-scheduling-hybrid-actions/  # 7 ページ
    sdp-job-triggers/                # 1 ページ
    sdp-discovery-profiles/          # 7 ページ
    sdp-discovery-actions-integrations/  # 8 ページ
    sdp-risk-analysis-access/        # 8 ページ
    recaptcha-overview-keys-setup/   # 14 ページ
    recaptcha-assessments/           # 10 ページ
    recaptcha-fraud-account-waf/     # 5 ページ
```

手書きの 14 カテゴリが合計 91 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/` のコマンド数（リリーストラック合算）: `dlp` 16（alpha のみ）/ `recaptcha` 32（GA 15・alpha 17）
- `references/rest/` のメソッド数: `dlp` 150（v2）/ `recaptchaenterprise` 24（v1）。`references/rest-schemas/` のスキーマ数: `dlp` 382 / `recaptchaenterprise` 89
- `references/iam/` のロール数: `dlp` 37（`dlp-1` ... `dlp-5`）/ `recaptchaenterprise` 4

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. gcloud コマンド → `references/gcloud/README.md` でグループを選ぶ。`gcloud dlp` は alpha のみ（GA・beta の `gcloud dlp` は無い。`gcloud alpha dlp ...` と書く）。`gcloud recaptcha` は GA と alpha があり、`policies` は alpha のみ
3. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/README.md` の索引で収録済みの API を確認し、その `references/rest-schemas/<api>/README.md`。`<api>` は `dlp` / `recaptchaenterprise`（分割投入中: メッセージ型は `references/rest-schemas/README.md` に載っている API（`dlp`）だけが収録済み。未収録の API と、収録済みの API でもページに無い型は、各 API の公式 REST リファレンスか、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` を引く）。`dlp` は REST が 2 ファイル、スキーマが 3 ファイルに分かれる
4. IAM ロール・権限 → `references/iam/README.md` から引く。`roles/dlp.*` は 5 ファイルに分かれるため全体を grep する
5. 旧名で探されたとき → Cloud DLP は Sensitive Data Protection、reCAPTCHA Enterprise は Google Cloud Fraud Defense を引く（API・gcloud・ロールは旧名のまま）
6. 公式ページが収録外のとき → 「対象外」の節の一覧を確認する

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックと `references/gcloud/` を引く。

分割投入中のカテゴリ（`rest-schemas/dlp`: 2 / 3 ページ）は、その README に載っているページだけが収録済み。

分割投入中: `references/rest-schemas/` は `dlp` のみ収録済みで、`recaptchaenterprise` は後続 PR で投入する。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud alpha dlp` / `gcloud recaptcha` のコマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| DLP API・reCAPTCHA Enterprise API の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| DLP API・reCAPTCHA Enterprise API のメッセージ型・enum を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| `roles/dlp.*`・`roles/recaptchaenterprise.*` の権限一覧を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| Sensitive Data Protection の概要・メソッドの種類・infoType・likelihood・infoType リファレンス（説明・カテゴリと提供地域・機微度スコア） | sdp-overview-infotypes | [references/sdp-overview-infotypes/README.md](references/sdp-overview-infotypes/README.md) |
| テキスト / 構造化テキストの検査（JSON の quickstart を含む）・対応ファイル形式・テンプレートの概念（InspectTemplate / DeidentifyTemplate）・inspection template の作成 | sdp-inspection-templates | [references/sdp-inspection-templates/README.md](references/sdp-inspection-templates/README.md) |
| custom infoType の種類と作成（regex・hotword による likelihood の調整・テーブル列） | sdp-custom-infotypes | [references/sdp-custom-infotypes/README.md](references/sdp-custom-infotypes/README.md) |
| 匿名化を使う場面と infoType detector の指定・テキスト / 画像の redaction の概念・仮名化・date shifting・bucketing・transformation details テーブル・Cloud KMS の wrapped key の作成 | sdp-deidentification-concepts | [references/sdp-deidentification-concepts/README.md](references/sdp-deidentification-concepts/README.md) |
| DLP API（`content.deidentify`）でテキスト・表を匿名化したい（infoType / record の変換・条件付き変換と record suppression・可逆変換・findings 数の上限） | sdp-deidentify-content | [references/sdp-deidentify-content/README.md](references/sdp-deidentify-content/README.md) |
| Cloud Storage のデータの匿名化コピー（概念・API / コンソール）、テキストの redaction（`content.deidentify`） | sdp-deidentify-storage | [references/sdp-deidentify-storage/README.md](references/sdp-deidentify-storage/README.md) |
| job trigger の概念・定期スキャンの quickstart・hybrid job（概念・作成・`hybridInspect` でのデータ送信）・action・findings の照会 | sdp-scan-scheduling-hybrid-actions | [references/sdp-scan-scheduling-hybrid-actions/README.md](references/sdp-scan-scheduling-hybrid-actions/README.md) |
| inspection job と job trigger の作成・一覧・取得・削除・即時実行（activate）・更新・新しい内容だけのスキャン | sdp-job-triggers | [references/sdp-job-triggers/README.md](references/sdp-job-triggers/README.md) |
| data profile（discovery）の概要・プロジェクト単位の BigQuery の設定・管理・分析（ファイルストアを含む）・トラブルシューティング・機微度 / リスクの算出 | sdp-discovery-profiles | [references/sdp-discovery-profiles/README.md](references/sdp-discovery-profiles/README.md) |
| discovery action・data profile の SCC への送信・Knowledge Catalog aspect（profile / inspection job）・機微度に基づくアクセス制御・secrets discovery（Cloud Run の環境変数）・BigQuery のガイドの索引・VPC-SC | sdp-discovery-actions-integrations | [references/sdp-discovery-actions-integrations/README.md](references/sdp-discovery-actions-integrations/README.md) |
| 再識別リスク分析の概念（k-anonymity・l-diversity・k-map・δ-presence）・k-map / δ-presence の計算・k-anonymity の可視化・IAM のアクセス制御・サービスエージェント・コストのベストプラクティス | sdp-risk-analysis-access | [references/sdp-risk-analysis-access/README.md](references/sdp-risk-analysis-access/README.md) |
| reCAPTCHA（Fraud Defense）の概要・tier の比較・導入手順・環境準備・キーの種類と作成 / 管理・Web / Android の組み込み・reCAPTCHA Classic と `v1beta1` からの移行・旧用語の対応 | recaptcha-overview-keys-setup | [references/recaptcha-overview-keys-setup/README.md](references/recaptcha-overview-keys-setup/README.md) |
| assessment の作成・解釈・annotation・追加シグナル・action・challenge の種類・iOS の組み込み・旧 SiteVerify・アクセス制御・キーの label | recaptcha-assessments | [references/recaptcha-assessments/README.md](references/recaptcha-assessments/README.md) |
| account defender・パスワード漏えい検査・WAF の概要と Cloud Armor 連携・Cloud Armor 向けの機能（action-token / session-token / challenge page） | recaptcha-fraud-account-waf | [references/recaptcha-fraud-account-waf/README.md](references/recaptcha-fraud-account-waf/README.md) |

後続 PR で投入するカテゴリ（分割投入中。投入後にツリーと上の表へ追加する）: `rest-schemas/recaptchaenterprise`。一部だけ収録済み: `rest-schemas/dlp`（2 / 3 ページ）。収録済みのページは各カテゴリの README.md の索引で確認する

## 他スキルとの使い分け

同じファミリーの 3 スキル:

- `gcp-ai-apis`（分割投入中で未配布。それまでは公式ドキュメント https://docs.cloud.google.com/ を引く） — Speech-to-Text・Text-to-Speech・Translation・Natural Language・Vision・Video Intelligence・Document AI・Agent Platform Vision・AI Commerce Search（Retail API）・Cloud Talent Solution。gcloud `ml` と該当 REST・IAM を持つ
- `gcp-dialogflow`（分割投入中で未配布。それまでは公式ドキュメント https://docs.cloud.google.com/ を引く） — Dialogflow CX / ES・Agent Assist。gcloud `alpha dialogflow`・REST `dialogflow`・IAM `dialogflow`
- `gcp-media-apis` — Transcoder API・Live Stream API・Video Stitcher API。gcloud `transcoder` / `alpha media`・REST `transcoder`・IAM `transcoder` / `livestream` / `videostitcher` / `mediaasset`

その他のスキル:

- `gcp-security` — Cloud Armor（bot management を含む）・Secret Manager・Cloud KMS / CMEK・VPC Service Controls・Web Risk の本体。reCAPTCHA 側の WAF 連携のガイドは本スキルの `recaptcha-fraud-account-waf`、Cloud Armor 側の設定は `gcp-security`
- `gcp-security-compliance` — Security Command Center と Model Armor。SDP の data profile を SCC に送る設定は本スキルの `sdp-discovery-actions-integrations`、job の SCC への公開 action（概要と hybrid job の例）は `sdp-scan-scheduling-hybrid-actions`、SCC 側の扱いは `gcp-security-compliance`
- `gcp-knowledge-catalog` — Knowledge Catalog（旧 Dataplex Universal Catalog）。SDP から送る aspect の設定手順は本スキル、Knowledge Catalog 側の entries / aspects の扱いは `gcp-knowledge-catalog`
- `gcp-bigquery` — BigQuery 本体（列レベルのアクセス制御・データマスキングを含む）。BigQuery を対象にした SDP の検査・profile は本スキル
- `gcp-storage` — Cloud Storage の本体。Cloud Storage を対象にした SDP のスキャン・匿名化は本スキル
- `gcp-messaging-workflows` — Pub/Sub。SDP の action の設定は本スキル、Pub/Sub 自体は `gcp-messaging-workflows`
- `gcp-gemini-enterprise-cx` / `gcp-agent-search` / `gcp-agent-platform` / `gcp-agent-platform-ml` / `google-gemini-api` — 生成 AI・ML・CX・検索の製品。本スキルの SDP は個人情報の検出・匿名化、reCAPTCHA / Fraud Defense は不正利用・ボットの判定で、これらとは別。Model Armor による LLM 入出力の保護は `gcp-security-compliance`
- `gcp-foundation` — IAM 全般・サービスアカウント・ADC。`roles/dlp.*` / `roles/recaptchaenterprise.*` は本スキルの `references/iam/`
- `gcp-client-libraries` — クライアントライブラリ共通パターン。`google-cloud-dlp` / `google-cloud-recaptcha-enterprise` の製品固有の呼び出しは本スキル
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金・クォータ・SLA・release notes・サンプル集
- 大きすぎて収録できなかったページ: `inspecting-storage`（ストレージのスキャン。実質 2,628 行）、`transformations-reference`（10,756 行）、`sensitive-data-protection-regulatory-compliance`（規制対応。9,208 行）、`examples-deid-tables`（7,684 行）、`creating-custom-infotypes-rules`（6,873 行）
- 画像の redaction のガイド（`redacting-sensitive-data-images`。概念は `sdp-deidentification-concepts` に収録）、inspection job の結果を SCC に送るガイド（`sending-results-to-scc`。data profile の送信は収録）
- Amazon S3 / Azure / Cloud SQL / Vertex AI の profile 設定
- reCAPTCHA の `fraud-reports` と `key-details-dashboards`（Markdown twin が 404 で取得できなかったため選定から除外）
- Sensitive Data Protection の Data Catalog 連携 2 機能（2025-09-30 に終了。ガイドは Knowledge Catalog 側のみ）
- 言語タブ（C++ / C# / Go / Java / PHP / Ruby。分量の都合で Node.js / Python も省いたページがある）。省略はページの Notes に記載
- Console の操作手順の細部

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-28（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14（IAM roles-permissions。`references/iam/` の各ページの Notes の取得日）
- gcloud は 593.0.0 の help。`dlp` は `gcloud alpha dlp` のみ、`recaptcha` は GA と alpha。REST は `google-api-python-client` v2.202.0 同梱の Discovery document（commit `ff24987`）。`dlp` は v2、`recaptchaenterprise` は v1 のみ
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/` `references/iam/` は機械生成。他の 14 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に `Corrected from the official docs:` として元の記述を残す。公式のプレースホルダーは原文のまま残している
- 匿名化は暗号化とは限らない。可逆性は変換ごとに異なり、各ページの記述に従う。例の `crypto_key` は公式の書き方のままで、本番では KMS で wrap した鍵を使う
- reCAPTCHA / Fraud Defense のトークンは必ずバックエンドの assessment で検証する。クライアント側の検査だけでは防御にならない
- 新しいメソッド・infoType・機能は公式 reference で確認する
