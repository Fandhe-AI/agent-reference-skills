---
name: gcp-sap-apps
description: >
  Google Cloud (GCP) の ABAP SDK (on-premises / any cloud v1.16・SAP BTP v1.1)・BigQuery Connector for SAP・Agent Platform SDK for ABAP (旧 Vertex AI)・SAP Datasphere・SAP Data Services・Google SecOps for SAP。BigQuery AI/ML SDK・Eventing Toolkit・UDM mapping・JWT / WIF 認証。HANA / HA / Agent for SAP は gcp-sap とは別。
user-invocable: false
---

# gcp-sap-apps

Google Cloud (GCP) の SAP アプリケーション連携・データ統合スキル。ABAP SDK for Google Cloud（2 エディション: on-premises or any cloud edition v1.16 / SAP BTP edition v1.1）の概要・インストール・認証（アクセストークン・JWT・Workload Identity Federation・API キー・OAuth 2.0）・開発・quickstart、BigQuery Toolkit for SAP、BigQuery AI and ML SDK for ABAP、Agent Platform SDK for ABAP（旧 Vertex AI SDK for ABAP。Gemini / Claude / Gemma・function calling・embeddings・Feature Store・Vector Search）、Business Eventing Toolkit for SAP、reference architectures、BigQuery Connector for SAP（planning・認証・replication 設定・運用・トラブルシューティング、版 2.15）、SAP データ統合（SAP Datasphere の CDS / SLT レプリケーション・SAP Data Services・Cloud Data Fusion plugins の入口）、Google SecOps for SAP（ログ収集・検出・SAP 応答連携）と SAP ログの UDM mapping を扱う。

参照本文は英語（公式ドキュメントの原語）。**本スキルは手書きのガイドのみで、機械生成ページ（gcloud・REST・IAM）は持たない。** SAP の solution guide には固有の IAM サービスページ・gcloud グループ・Discovery document が無い。ABAP SDK のクラスリファレンス（`googcl_*`）も収録しない（下記「対象外」）。SAP 基盤側（SAP HANA・NetWeaver・Pacemaker HA・Agent for SAP・認定マシンタイプ・Bare Metal Solution for SAP・RISE with SAP）は姉妹スキル `gcp-sap`。

## 重要な注意

- **2 エディションの統合ページ**: ABAP SDK の多くのページは on-premises or any cloud edition（v1.16）と SAP BTP edition（v1.1）を 1 ページにまとめている。エディションごとの条件（BTP は Gemini のみ・on-premises のみの機能など）が表や小節で分かれるため、自分の環境のエディションの列・小節だけを使う。`install-config-*` と `troubleshooting-*` はエディション別のページ（`-on-premises-or-any-cloud` / `-btp`）
- **ページ名と製品名の揺れ**: Agent Platform SDK for ABAP は旧 Vertex AI SDK for ABAP。カテゴリ名・ファイル名は `vertex-ai-*` のまま。SAP BTP の Fiori アプリや prototyping のデモ文言に旧名が残り、on-premises の IMG ノードは新名で、ページは原文どおり転記している（`abap-sdk-vertex-ai-setup/vertex-ai-sdk-overview.md` の Notes）
- **v1.16 へ上げる前に（on-premises or any cloud edition のみ）**: ① SDK のパス・クエリ引数に対する自作コードの `cl_http_utility=>escape_url` を外す（v1.16 は自動エンコードのため、残すと二重エンコードで HTTP 400 / 404）。1.15 以前では、空白を含むオブジェクト名を `DELETE_OBJECTS` に渡すときに今も必要。② RFC destination を使うなら、呼び出すダイアログ / バックグラウンドユーザーのロールに `S_RFC_ADM`（`ACTVT = 03`）を付ける。③ Cloud Storage content repository の `putCert` / `OAC0` 証明書送信 / `CSADMIN` は、権限を持つ非サービスのダイアログユーザーで明示ログインする（匿名・SICF の既定ログオンは HTTP 401）
- **SAP Note は S-user ログインが必要**: 本文は番号とリンクを原文のまま引用するだけで、内容を要約しない。S-user ID・有効なサポート契約が前提の手順がある（`abap-sdk-install-config/install-config-prerequisites.md`）。公式ページの綴りの食い違い（例: `planning-software-and-security.md` の SAP Note 22798102 とリンク先 2798102）は Notes に残している
- **稼働中の SLT レプリケーションを変える手順**: テーブル構造の変更（SLT トリガーの再作成・`LTRC` のリセット・Pub/Sub / BigQuery オブジェクトの削除）は、本番の前に非本番システムで試す（`bigquery-connector-operations/operations-field-definitions-and-table-structure.md`）
- **取り消せない移行**: `bigquery-connector-operations/migration-streaming-to-cdc-replication.md` は streaming データレプリケーションから Pub/Sub 経由の CDC への不可逆な移行。実行前に必ず読む
- **認証情報**: JWT の P12 キー・API キー・Secret Manager・クライアントキー（`/GOOG/CLIENT_KEY`）の手順は、秘密情報を SAP / Secret Manager 以外へ置かない。設定例のサービスアカウント・キー名はプレースホルダー
- **Preview**: SecOps for SAP の自動応答（SAP RFC Gateway・SOAR の mitigation actions）は Preview（`secops-for-sap/configure-sap-response-integration.md`）。Pre-GA の条件（"as is"・サポート限定）が適用される
- **ABAP の手順は SAP 側の権限・トランスポートが前提**: トランスポート（`K900614.GM1` 等）のインポート順・STRUST 証明書・権限は、各ページの手順どおりに本番前の環境で確認する

## 非推奨・終了

原文を引用し、適用範囲を限定する。

- BigQuery Connector for SAP の版のライフサイクル（出典: https://docs.cloud.google.com/sap/docs/sap-on-gc-versions）。対象は Connector の版で、ABAP SDK や SAP LT Replication Server の終了ではない
  - `| **BigQuery Connector for SAP** | **Earlier than 2.0** | **Major** | **Deprecated** | **May 31, 2019** | **January 30, 2023** |`
  - `| BigQuery Connector for SAP | 2.1 | Minor | Supported | June 06, 2022 | September 25, 2023 |`（2.0 は January 31, 2022 / September 25, 2023）
  - 本スキルの Connector ページは planning guide の版 2.15（latest）に基づく（`bigquery-connector-planning/planning-transactions-language-licensing.md`）。版の表そのものは `gcp-sap` の `sap-overview` カテゴリ
- Agent Platform SDK for ABAP は旧称 Vertex AI SDK for ABAP からの改名で、終了ではない
- SecOps for SAP の自動応答は Preview（機能の状態で、終了告知ではない）
- SAP BTP の service broker（scp）は原文に "**DEPRECATED:** This solution is deprecated." とあり収録していない（https://docs.cloud.google.com/sap/docs/scp/scp-cf-gcp-service-broker-guide）

## ディレクトリ構成

```text
skills/gcp-sap-apps/
  SKILL.md
  references/
    abap-sdk-overview/                    # ABAP SDK 概要・2 エディション・サポート診断情報・quickstart 索引
      README.md
      <page>.md
    abap-sdk-install-config/              # 前提・インストール（on-prem / BTP）・エンドポイント / RFC destination / service map・テーブル・トラブルシューティング
      README.md
      <page>.md
    abap-sdk-authentication/              # 認証方式の選び方・アクセストークン・JWT・WIF・API キー・Workspace OAuth・BTP
      README.md
      <page>.md
    abap-sdk-developer/                   # コード構成・エラーとログ・開発ツール・Cloud Storage content repository
      README.md
      <page>.md
    abap-sdk-eventing-toolkit/            # Business Eventing Toolkit for SAP（CloudEvents・publish・イベントリスナー）
      README.md
      <page>.md
    abap-sdk-quickstarts/                 # Address Validation・Pub/Sub・Document AI・Translation・Cloud Run functions
      README.md
      <page>.md
    abap-sdk-reference-architectures/     # BigQuery ML・RAG（ingestion / serving）・DLP・Business rule engine・Chat apps・Vector Search
      README.md
      <page>.md
    abap-sdk-bigquery-toolkit/            # BigQuery Toolkit for SAP（データ転送・設定・replication・運用・エラー処理）
      README.md
      <page>.md
    abap-sdk-bigquery-ai-ml/              # BigQuery AI and ML SDK for ABAP（saved queries・Gemini・embeddings・vector search）
      README.md
      <page>.md
    abap-sdk-vertex-ai-setup/             # Agent Platform SDK for ABAP: 概要・インストール・prototyping・demo・ADK agent 呼び出し
      README.md
      <page>.md
    abap-sdk-vertex-ai-models/            # Gemini / Claude / Gemma・function calling（SAP function module・BTP OData）
      README.md
      <page>.md
    abap-sdk-vertex-ai-search/            # embeddings・Feature Store・Vector Search（index 作成・更新・クエリ）
      README.md
      <page>.md
    bigquery-connector-planning/          # Connector 概要・インストール・要件・ネットワーク・性能・型対応・ライセンス
      README.md
      <page>.md
    bigquery-connector-authentication/    # Connector のアクセストークン・JWT・プロジェクト別サービスアカウント・SAP 側共通設定
      README.md
      <page>.md
    bigquery-connector-config/            # replication 設定（LTRC・mass transfer・トークンキャッシュ・検証）
      README.md
      <page>.md
    bigquery-connector-operations/        # 性能チューニング・chunk size・transport・監視・ユーティリティ・CDC 移行
      README.md
      <page>.md
    bigquery-connector-troubleshooting/   # ログ・設定 / 認可エラー・HTTP / SSL / データエラー・Pub/Sub / Cloud Storage エラー
      README.md
      <page>.md
    sap-data-integration/                 # SAP Datasphere（CDS / SLT）・SAP Data Services・Cloud Data Fusion plugins の入口
      README.md
      <page>.md
    secops-for-sap/                       # Google SecOps for SAP: 計画・環境準備・collector・応答連携・検出・トラブルシューティング
      README.md
      <page>.md
    secops-udm-mapping/                   # SAP ログソース（HANA Audit・Change Document・Security Audit・Web Dispatcher・Gateway・ICM）の UDM mapping
      README.md
      <page>.md
```

`gcloud/` `rest/` `rest-schemas/` `iam/` のディレクトリは本スキルに無い。`samples/` と `scripts/` も無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
2. そのカテゴリの `references/<category>/README.md` を Read し、目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する。エディション（on-premises / BTP）の条件と、そのページの Notes の Source 行にある版・取得日を確認してから当てはめる
4. ABAP SDK の認証は `abap-sdk-authentication`、BigQuery Connector の認証は `bigquery-connector-authentication`（別の仕組み）。どちらの製品かを先に決める
5. SAP 基盤（HANA・NetWeaver・HA・Agent for SAP・認定マシンタイプ・BMS）は `gcp-sap` を引く
6. ABAP SDK のクラス・メソッドの詳細は公式のクラスリファレンス（対象外の節の URL）。本スキルはガイドのみ

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| ABAP SDK の用途・2 エディションの違い・サポートに渡す診断情報・quickstart 一覧を知りたい | abap-sdk-overview | [references/abap-sdk-overview/README.md](references/abap-sdk-overview/README.md) |
| ABAP SDK の前提・トランスポートのインポート・BTP のインストール・RFC destination（`S_RFC_ADM`）・PQC（TLS 1.3）・`/GOOG/SERVIC_MAP`・`/GOOG/CLIENT_KEY`・v1.16 更新・エラー調査 | abap-sdk-install-config | [references/abap-sdk-install-config/README.md](references/abap-sdk-install-config/README.md) |
| 認証方式を選ぶ・JWT（P12 / STRUST）・Workload Identity Federation・API キー（SSF / Secret Manager）・BTP の XSUAA | abap-sdk-authentication | [references/abap-sdk-authentication/README.md](references/abap-sdk-authentication/README.md) |
| ABAP SDK のクライアント stub・パラメーター（URL 自動エンコード）・例外（`/GOOG/CX_SDK`）・ログ・code wizard・Cloud Storage を content repository にする | abap-sdk-developer | [references/abap-sdk-developer/README.md](references/abap-sdk-developer/README.md) |
| SAP のイベントを CloudEvents で Pub/Sub・Cloud Run functions・FCM へ publish・BOR / RAP / IDoc のイベントリスナー | abap-sdk-eventing-toolkit | [references/abap-sdk-eventing-toolkit/README.md](references/abap-sdk-eventing-toolkit/README.md) |
| ABAP から Address Validation・Pub/Sub・Document AI・Translation・Cloud Run functions を最小構成で呼ぶ | abap-sdk-quickstarts | [references/abap-sdk-quickstarts/README.md](references/abap-sdk-quickstarts/README.md) |
| SAP + Google Cloud の構成例（BigQuery ML 予測・RAG の ingestion / serving・DLP・Gemini ルールエンジン・Google Chat アプリ・Vector Search） | abap-sdk-reference-architectures | [references/abap-sdk-reference-architectures/README.md](references/abap-sdk-reference-architectures/README.md) |
| BigQuery Toolkit for SAP でデータ転送・`REPLICATE_DATA`・chunk size・エラー処理・`/GOOG/BQTR` エラー | abap-sdk-bigquery-toolkit | [references/abap-sdk-bigquery-toolkit/README.md](references/abap-sdk-bigquery-toolkit/README.md) |
| ABAP から BigQuery の saved query・Gemini 問い合わせ・embeddings 生成・vector search | abap-sdk-bigquery-ai-ml | [references/abap-sdk-bigquery-ai-ml/README.md](references/abap-sdk-bigquery-ai-ml/README.md) |
| Agent Platform SDK for ABAP（旧 Vertex AI SDK）の概要・インストール・API キーでの prototyping・デモ・ADK agent 呼び出し | abap-sdk-vertex-ai-setup | [references/abap-sdk-vertex-ai-setup/README.md](references/abap-sdk-vertex-ai-setup/README.md) |
| ABAP から Gemini / Claude / Gemma を呼ぶ・マルチモーダル・function calling（SAP function module / BTP OData） | abap-sdk-vertex-ai-models | [references/abap-sdk-vertex-ai-models/README.md](references/abap-sdk-vertex-ai-models/README.md) |
| ABAP から embeddings 生成・Feature Store・Vector Search の index 作成 / 更新 / クエリ | abap-sdk-vertex-ai-search | [references/abap-sdk-vertex-ai-search/README.md](references/abap-sdk-vertex-ai-search/README.md) |
| BigQuery Connector for SAP の概要・3 つの replication 経路・要件・RFC destination・PQC・性能計画・型対応・ライセンス | bigquery-connector-planning | [references/bigquery-connector-planning/README.md](references/bigquery-connector-planning/README.md) |
| SAP LT Replication Server から Google Cloud への認証（アクセストークン・JWT・プロジェクト別サービスアカウント・TLS / RFC 共通設定） | bigquery-connector-authentication | [references/bigquery-connector-authentication/README.md](references/bigquery-connector-authentication/README.md) |
| `LTRC` の replication 設定・`/GOOG/SLT_SETTINGS` mass transfer・Pub/Sub / Cloud Storage 経路の設定・検証 | bigquery-connector-config | [references/bigquery-connector-config/README.md](references/bigquery-connector-config/README.md) |
| Connector の性能チューニング・transport・監視・Load Simulation・テーブル構造の変更・streaming から CDC への移行 | bigquery-connector-operations | [references/bigquery-connector-operations/README.md](references/bigquery-connector-operations/README.md) |
| Connector のエラー（400 / 401 / 403 / 413 / 503・SSL・Pub/Sub スキーマ・レコード欠落 / 過多）の原因と対処 | bigquery-connector-troubleshooting | [references/bigquery-connector-troubleshooting/README.md](references/bigquery-connector-troubleshooting/README.md) |
| SAP Datasphere の replication flow（CDS / SLT）で S/4HANA から BigQuery・SAP Data Services での初期 / 差分ロード・Cloud Data Fusion plugins | sap-data-integration | [references/sap-data-integration/README.md](references/sap-data-integration/README.md) |
| Google SecOps に SAP ログを取り込む（RISE LogServ・Bindplane・collector）・YARA-L ルール・SAP 応答連携 | secops-for-sap | [references/secops-for-sap/README.md](references/secops-for-sap/README.md) |
| SAP HANA Audit・Change Document・Security Audit・Web Dispatcher・Gateway・ICM ログの UDM フィールド対応を引く | secops-udm-mapping | [references/secops-udm-mapping/README.md](references/secops-udm-mapping/README.md) |

## 他スキルとの使い分け

- `gcp-sap` — 姉妹スキル。SAP HANA・NetWeaver・Pacemaker HA（SLES / RHEL）・Google Cloud's Agent for SAP（Backint・ディスクスナップショット・監視）・SAP 認定マシンタイプ・Bare Metal Solution for SAP・RISE with SAP・SAP のバージョンライフサイクル表（`sap-overview`）。本スキルは SAP のアプリケーション連携・データ統合・AI・セキュリティ
- `gcp-bigquery` — BigQuery 本体（データセット・テーブル・クエリ・BigQuery ML・Data Transfer）。BigQuery Connector for SAP・BigQuery Toolkit・BigQuery AI and ML SDK for ABAP（ABAP 側の呼び出し）は本スキル
- `gcp-agent-platform` — Agent Platform（旧 Vertex AI）本体・Gemini の推論・RAG Engine・Vector Search・Agent Runtime。Agent Platform SDK for ABAP は本スキル（`abap-sdk-vertex-ai-*`）
- `gcp-agent-platform-ml` — Agent Platform の ML 運用側（Feature Store・Model Registry・training・pipelines）。ABAP から Feature Store を呼ぶ手順は本スキル
- `google-gemini-api` — Gemini Developer API・Google AI Studio の API キー。prototyping の手順（`vertex-ai-sdk-quick-prototyping.md`）は ABAP からの呼び出し側のみ
- `gcp-integration` — Application Integration の SAP trigger・Integration Connectors。Eventing Toolkit が FCM・Integration Connectors へ publish する ABAP 側の手順は本スキル
- `gcp-data-pipelines` — Cloud Data Fusion・Dataflow 本体。SAP 向け plugins の入口と Datasphere / SAP Data Services の BigQuery レプリケーションは本スキル（`sap-data-integration`）
- `gcp-security` — Cloud KMS・Secret Manager・IAP など。JWT / API キーを Secret Manager に置く SAP 側の手順は本スキル
- `gcp-foundation` — IAM の基盤・サービスアカウント・Workload Identity Federation の一般論・ADC。ABAP SDK の WIF（`/GOOG/CL_AUTH_WIF_BASE`）と BigQuery Connector の認証設定は本スキル
- `gcp-observability` — Cloud Logging・Cloud Monitoring・PromQL。Connector の監視ポイントと dead-letter topic の PromQL は本スキル（`operations-monitoring.md`）
- `gcp-networking` — VPC・Private Service Connect・Cloud NAT・VPN / Interconnect。SAP からの RFC destination・プロキシ・PSC 経由の接続設定は本スキル
- `gcp-load-balancing` — Cloud Load Balancing。SAP 側の接続設定ではなくロードバランサー自体は別
- `gcp-iac` — Terraform・Deployment Manager。SAP の Terraform module は `gcp-sap`、Deployment Manager の SAP ガイドは収録していない
- `gcp-devops` — Workload Manager の SAP 評価・Guided Deployment
- `gcp-compute` — Compute Engine・M 系マシンタイプ・Bare Metal Solution 製品ドキュメント
- `gcp-storage` — Cloud Storage 本体・Backup and DR・Filestore・NetApp Volumes。Cloud Storage を ArchiveLink の content repository にする ABAP 側は本スキル（`implement-gcs-sap-content-repository.md`）
- `gcp-hybrid-migration` — Migration Center の SAP sizing
- `gcp-ai-apis` — Document AI・Cloud Translation などの AI API 本体。quickstart の ABAP からの呼び出しは本スキル
- `gcp-messaging-workflows` — Pub/Sub 本体・Eventarc。ABAP からの publish は本スキル
- `gcp-run` — Cloud Run・Cloud Run functions 本体
- `gcp-sdp-fraud-defense` — Sensitive Data Protection（Cloud DLP）本体。SAP BTP edition での DLP 連携の構成例は本スキル（`data-protection-with-cloud-dlp.md`）
- `gws` — Google Chat・Google Workspace。SAP 通知を Chat に送る構成例は本スキル（`google-chat-apps-for-sap.md` / `interactive-google-chat-apps-for-sap.md`）
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/sap/docs/ 配下）。

- **ABAP SDK のクラスリファレンス**（`googcl_*` / `/GOOG/CL_*` のクラス・メソッド定義、約 565 ページ）— ガイドのみを収録する方針のため。索引ページ: on-premises or any cloud edition https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview ／ SAP BTP edition https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview
- **Deployment Manager のガイド** — 終了済みの製品のため。DM の終了と Terraform 一般は `gcp-iac`
- **索引・ランディングページ**（ABAP SDK の BTP 版 / on-premises 版のランディング・reference architectures の索引・BigQuery Connector のランディング・SAP データ統合ガイドの索引）— リンクの列挙のみで本文が無いため。内容は各ガイドに収録
- **BigQuery Connector の認証方式の選択表のスタブ** — 各方式のページ（`bigquery-connector-authentication`）に収録
- **Code wizard の iframe ページ** — 本文が無く（iframe のみ）、手順は `abap-sdk-developer` に収録
- **SAP BTP の service broker（scp）** — 原文に "**DEPRECATED:** This solution is deprecated." とあるため
- **SAP HANA / NetWeaver / HA / Agent for SAP / BMS / RISE** — `gcp-sap` に収録
- **Google SecOps 本体**（SecOps の一般的な使い方）— 本体を収録するスキルが無く、本スキルは SAP 連携部分のみ。公式の SecOps ドキュメントを確認する
- **機械生成ページ**（gcloud・REST・IAM）— SAP の solution guide に該当するサービスページが無い

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-30（`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）。2026-12-24 に英語版 HTML（`?hl=en`）で on-premises or any cloud edition のインストール・設定・トラブルシューティング・認証・開発・Cloud Storage content repository・診断情報・quickstart 索引と PQC の節を照合。同日に BigQuery Toolkit・BigQuery AI and ML SDK・Eventing Toolkit・quickstart 各手順・Agent Platform SDK for ABAP 系・`serving-subsystem-sap`・ABAP SDK の概要の 47 ページも今の原文と照合した。各ページの取得日は Notes の Source 行
- **各ページの版表記は、そのページを最後に照合した時点の版**: v1.16 は 2026-12-24 に照合したページ。取得日が 2026-11-30 のページ（`serving-subsystem-sap` 以外の reference architectures など）は再照合していない。v1.16 で ABAP コードを書くときは、上の「v1.16 へ上げる前に」も適用する
- `S_RFC_ADM` の注意は、`references/abap-sdk-install-config/config-endpoints-and-service-map.md` を正とする。権限が無いと呼び出しが失敗し、各ページは単独で読まれるため、認証・Eventing・BigQuery Toolkit・BigQuery AI/ML・Agent Platform・content repository の各ページにも同じ 1 文を置いている。要件が変わったときは `S_RFC_ADM` を grep してまとめて直す
- 版（各ページの記載による）: ABAP SDK は on-premises or any cloud edition v1.16・SAP BTP edition v1.1、BigQuery Connector for SAP は planning guide の版 2.15（latest）。ほかに版を記載したページは各ページの Notes を確認
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- 本スキルの 20 カテゴリはすべて手書き。`gcp-sap` の認定マシンタイプの表は取得日の異なる別データ（本スキルには無い）
- ページは 2 エディション・複数の replication 経路を 1 ページに統合しているものがある。エディション・経路ごとの条件を表と小節で確認してから当てはめる
- SAP Note の内容は S-user ログインが必要で確認していない。番号とリンクは公式ページの記載どおり
- 新しいフラグ・機能・版は公式ドキュメントで確認する
