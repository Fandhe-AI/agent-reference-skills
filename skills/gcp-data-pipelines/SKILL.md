---
name: gcp-data-pipelines
description: >
  Google Cloud (GCP) のデータパイプライン基盤 (Dataflow / Managed Service for Apache Spark (旧 Dataproc) / Managed Airflow (旧 Cloud Composer) / Data Fusion / Datastream / Dataproc Metastore)。Apache Beam・Flex Template・PySpark・Serverless for Apache Spark・DAG・CDC・Orchestration Pipelines、gcloud dataflow / dataproc / composer。Dataflow SQL 終了、Airflow Legacy Gen 1 の終了予定。BigQuery は gcp-bigquery。
user-invocable: false
---

# gcp-data-pipelines

Google Cloud (GCP) のデータパイプライン（バッチ / ストリーミング処理・Spark / Hadoop・ワークフロー オーケストレーション・CDC レプリケーション・Hive メタストア）系スキル。Dataflow（Apache Beam パイプライン・pipeline options・Flex Template / classic template・Google 提供 template・Data Pipelines・managed I/O・BigQuery / Pub/Sub / Kafka の読み書き・exactly-once・Streaming Engine・update / drain / cancel・Horizontal Autoscaling・Dataflow Prime・FlexRS・worker VM・custom container・サービス アカウント・CMEK・ネットワーク・モニタリング・lineage）、Managed Service for Apache Spark（旧 Dataproc。クラスタ・autoscaling・secondary worker・Enhanced Flexibility Mode・ジョブ・workflow template・Serverless for Apache Spark の batch / session / premium tier・IAM・ネットワーク・CMEK・Cloud Storage / BigQuery コネクタ・Spark stored procedure・Spark lineage）、Managed Airflow（旧 Cloud Composer。Gen 3 の環境作成・更新・アップグレード・スケーリング・DAG の作成 / テスト / スケジュール・Python 依存関係・Airflow connection・KubernetesPodOperator・Dataflow / Spark 連携・アクセス制御・VPC Service Controls・モニタリング・トラブルシューティング）、Orchestration Pipelines（YAML DSL・Managed Airflow をランナーにしたデプロイ）、Cloud Data Fusion（インスタンス・ネットワーク・セキュリティ・Studio / Wrangler・プラグイン・macro・compute profile・Transformation Pushdown・Replication）、Datastream（MySQL / PostgreSQL のソース・接続プロファイル・stream・BigQuery 宛先）、Dataproc Metastore（Hive metastore・サービス作成・メタデータの import / export / backup・federation）を扱う。加えて gcloud 8 グループ・REST（Discovery）7 API・IAM 14 ファイルを収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 名前の対応（旧名を併記して検索する）

- **Managed Service for Apache Spark** = 旧 Dataproc / Dataproc on Compute Engine / Dataproc Serverless。release notes での新名の初出は 2026-04-02、console 統合の告知は 2026-04-03。gcloud は `gcloud dataproc`、API は `dataproc.googleapis.com`、ロールは `roles/dataproc.*` のまま。ガイドや生成ページでは新旧どちらの名前も出る
- **Managed Service for Apache Airflow**（"Managed Airflow"）= 旧 Cloud Composer。Gen 3 / Gen 2 / Legacy Gen 1 は旧 Cloud Composer 3 / 2 / 1。改称の告知は 2026-04-15。gcloud は `gcloud composer`、API は `composer.googleapis.com` のまま
- **改称していないもの**: Dataflow（Apache Beam）、Dataproc Metastore、Cloud Data Fusion、Datastream、Orchestration Pipelines、Data Pipelines

## 非推奨・終了（原文のまま、範囲を限る）

- **Managed Airflow の Legacy Gen 1 と Gen 2 の 2.0.x**: 2026-09-15 に planned end of life。Legacy Gen 1 の原文は「On **September 15, 2026** , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them.」。2026-12-24 に再取得したページもまだ未来形で書かれている。製品全体の終了ではなく、Gen 3 は対象外。Gen 2 の 2.1.x 以降も対象外（`airflow-overview-versions/composer-versioning-overview.md`。Legacy Gen 1 は `airflow-create-environments/create-environments.md` にも記載）。本スキルのガイドは Gen 3 が中心で、Gen 2 / Legacy Gen 1 のガイド本文は収録しない
- **Managed Airflow の Gen 2 の新版**: 2027 年 4 月より後は新しい版を出さない（2026-12-02 の release note）。既存版の利用、リリース済みの版への upgrade、リリース済みの版での新規環境作成（版のリリースから 12 か月以内。延長対象の版は 18 か月）は続けられる。asia-south2・me-central2・me-west1・northamerica-northeast2・southamerica-west1 では Gen 2 環境を新規作成できない（2026-12-04 の release note。既存環境は影響なし）。上の 2.0.x の終了とは別（`airflow-overview-versions/composer-versioning-overview.md`）
- **Dataflow の NVIDIA T4 / P4 GPU**: 2027-08-01 に End of Life（`dataflow-overview-beam-pipelines/service-options.md` の `worker_accelerator`）。**Dataflow SQL** は 2024-07-31 に非推奨、2025-01-31 に終了。Dataflow SQL の告知は公式の deprecations ページ（https://docs.cloud.google.com/dataflow/docs/deprecations ）に基づき、references 本文には専用ページがない（Dataflow SQL のガイドは収録しない）
- **Managed Service for Apache Spark の serverless runtime 4.0 で使えないもの**: SparkR のバッチ、Jupyter セッション、Persistent History Server、staging bucket など。OpenLineage の `datacatalog` / `kinesis` transport は runtime 1.2.93 / 2.2.93（2026-12-10）で削除（`spark-serverless/serverless-overview.md`）
- **Dataproc Metastore の Hive Metastore 1.2.2 / 2.2.0**: 非推奨で、これらの版ではサービスを新規作成できない。既存サービスは動作を続ける（`dataproc-metastore/version-policy.md` の Notes。同ページの本文の対応表には両版が載っており、release notes との食い違いを Notes に記載）
- **Cloud Data Fusion 6.11.2 の破壊的変更**（2026-12-23）: 全 edition で RBAC が必須（無効化不可）、Amazon EMR / Remote Hadoop provisioner と custom dataset module の deploy の削除、Wrangler の JEXL に class の allowlist。upgrade 前にロール付与と pipeline の停止が必要（`data-fusion-instances-security/upgrading.md`）
- **Datastream の API v1alpha1**: 非推奨で、v1 が GA（機械生成の REST リファレンス `references/rest/` の Datastream API のページの Notes に公式の原文を引用）。新しいコードは v1 を使う

## ディレクトリ構成

```text
skills/gcp-data-pipelines/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  task-map.md                     # タスク → カテゴリ マッピング（手書きガイド。SKILL.md から分離）
  references/
    gcloud/          # 機械生成: gcloud 593.0.0（取得 2026-11-28）/ 596.0.1（取得 2026-12-23）（グループごとの README・ページ）
    iam/             # 機械生成: IAM roles-permissions reference（14 ファイル）
    rest/            # 機械生成: Discovery 由来のメソッド表（7 API）
    rest-schemas/    # 機械生成: Discovery 由来のメッセージスキーマ（7 API）
    airflow-create-environments/
    airflow-dags/
    airflow-operators-integrations/
    airflow-overview-versions/
    airflow-security-networking-troubleshooting/
    data-fusion-instances-security/
    data-fusion-pipelines-replication/
    dataflow-io-streaming/
    dataflow-overview-beam-pipelines/
    dataflow-security-monitoring/
    dataflow-templates-data-pipelines/
    dataflow-updates-autoscaling-workers/
    dataproc-metastore/
    datastream/
    orchestration-pipelines/
    spark-cluster-scaling-compute/
    spark-connectors-bigquery/
    spark-jobs-workflows/
    spark-overview-clusters/
    spark-security-iam-networking/
    spark-serverless/
```

各カテゴリの下位ディレクトリ・gcloud グループ・REST API・IAM ファイルの全一覧と、ページ名の型・注記は [layout.md](layout.md) を読む。カテゴリ配下のページ名を知りたいとき、gcloud グループや IAM ファイルの対応を確かめたいときに引く。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/README.md` からグループの README（例: `references/gcloud/dataflow/README.md`）→ グループページ・コマンドページを引く。GA は help の verbatim、alpha / beta は NAME と SYNOPSIS（GA の無いコマンドは EXAMPLES か SYNOPSIS から作った最小の例も）なので、フラグの詳細が要るときは `gcloud alpha|beta <command> --help` を使う。`data-fusion`・`datapipelines`・`orchestration-pipelines` は beta のみ
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は上記 7 API。Managed Service for Apache Spark は `dataproc`、Managed Airflow は `composer`、Data Fusion は `datafusion`
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く。ロール ID（例: `roles/dataflow.developer`・`roles/dataproc.editor`・`roles/composer.worker`・`roles/datafusion.admin`・`roles/datastream.admin`・`roles/metastore.editor`）で `references/iam/` 配下を grep して該当ファイルを特定する。Managed Airflow と Dataflow は `-1` `-2` `-3` に分かれる。`roles/dataproc.*` は `dataproc.md`
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. Dataflow は 5 カテゴリ、Managed Service for Apache Spark は 6、Managed Airflow は 5、Data Fusion は 2、残りは 1 プロダクト 1 カテゴリ（Orchestration Pipelines・Datastream・Dataproc Metastore）。Dataflow は概要・template・I/O・更新とスケーリング・セキュリティのどれか、Spark は Serverless かクラスタか・ジョブか・セキュリティか・コネクタか、Managed Airflow は環境か・DAG か・連携か・運用かで選ぶ
6. 新旧の名前で引くとき: 旧 Dataproc → `spark-*`、旧 Cloud Composer → `airflow-*`。ガイド内でも新旧どちらの表記も出る
7. 非推奨・終了を確認するときは `airflow-overview-versions/composer-versioning-overview.md`（Managed Airflow の版と終了予定）、`dataflow-overview-beam-pipelines/service-options.md`（GPU の End of Life）、`dataproc-metastore/version-policy.md`（Hive の版）、`data-fusion-instances-security/version-support-policy.md`（Data Fusion の版）を引く

`samples/` と `scripts/` は本スキルに無い。コマンドは `references/gcloud/` と各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

手書きガイド（Dataflow・Managed Service for Apache Spark・Managed Airflow・Orchestration Pipelines・Data Fusion・Datastream・Dataproc Metastore）の概念・手順のタスク対応行は [task-map.md](task-map.md) にある。概念・手順を探すときは先にそちらを読む。gcloud・IAM・REST の行は下表。

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| gcloud のコマンド・フラグを調べたい（8 グループ） | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `gcloud dataflow`（jobs・flex-template・snapshots・yaml・logs・metrics 等）のフラグを調べたい | gcloud/dataflow | [references/gcloud/dataflow/README.md](references/gcloud/dataflow/README.md) |
| `gcloud dataproc`（clusters・jobs・batches・sessions・workflow-templates・autoscaling-policies 等）のフラグを調べたい | gcloud/dataproc | [references/gcloud/dataproc/README.md](references/gcloud/dataproc/README.md) |
| `gcloud metastore`（Dataproc Metastore の services・federations・locations・operations）のフラグを調べたい | gcloud/metastore | [references/gcloud/metastore/README.md](references/gcloud/metastore/README.md) |
| `gcloud composer`（Managed Airflow の environments・operations）のフラグを調べたい | gcloud/composer | [references/gcloud/composer/README.md](references/gcloud/composer/README.md) |
| `gcloud datastream`（streams・connection-profiles・private-connections 等）のフラグを調べたい | gcloud/datastream | [references/gcloud/datastream/README.md](references/gcloud/datastream/README.md) |
| `gcloud beta datapipelines`（Data Pipelines の pipeline。beta のみ）のコマンドを調べたい | gcloud/datapipelines | [references/gcloud/datapipelines/README.md](references/gcloud/datapipelines/README.md) |
| `gcloud beta data-fusion`（Cloud Data Fusion。beta のみ）のコマンドを調べたい | gcloud/data-fusion | [references/gcloud/data-fusion/README.md](references/gcloud/data-fusion/README.md) |
| `gcloud beta orchestration-pipelines`（init・validate・deploy 等。beta のみ）のコマンドを調べたい | gcloud/orchestration-pipelines | [references/gcloud/orchestration-pipelines/README.md](references/gcloud/orchestration-pipelines/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/dataflow.*` / `roles/dataproc.*` / `roles/composer.*` / `roles/datafusion.*` / `roles/datastream.*` / `roles/metastore.*` / `roles/datapipelines.*` / `roles/managedflink.*` 等） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| 各 API のメソッド | rest/composer、rest/dataflow、rest/datafusion、rest/datapipelines、rest/dataproc、rest/datastream、rest/metastore | [references/rest/composer/README.md](references/rest/composer/README.md)、[references/rest/dataflow/README.md](references/rest/dataflow/README.md)、[references/rest/datafusion/README.md](references/rest/datafusion/README.md)、[references/rest/datapipelines/README.md](references/rest/datapipelines/README.md)、[references/rest/dataproc/README.md](references/rest/dataproc/README.md)、[references/rest/datastream/README.md](references/rest/datastream/README.md)、[references/rest/metastore/README.md](references/rest/metastore/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型 | rest-schemas/`<api>`（rest/ と同じ 7 API） | [references/rest-schemas/composer/README.md](references/rest-schemas/composer/README.md)、[references/rest-schemas/dataflow/README.md](references/rest-schemas/dataflow/README.md)、[references/rest-schemas/datafusion/README.md](references/rest-schemas/datafusion/README.md)、[references/rest-schemas/datapipelines/README.md](references/rest-schemas/datapipelines/README.md)、[references/rest-schemas/dataproc/README.md](references/rest-schemas/dataproc/README.md)、[references/rest-schemas/datastream/README.md](references/rest-schemas/datastream/README.md)、[references/rest-schemas/metastore/README.md](references/rest-schemas/metastore/README.md) |

## 他スキルとの使い分け

- `gcp-bigquery` — BigQuery 本体・SQL・BigQuery ML・Dataform・Data Transfer Service。本スキルは Dataflow / Spark / Datastream から BigQuery を読み書きする側（`dataflow-io-streaming`・`spark-connectors-bigquery`・`datastream`）
- `gcp-messaging-workflows` — Pub/Sub・Eventarc・Workflows・Managed Service for Apache Kafka。本スキルは Dataflow からの Pub/Sub / Kafka の読み取り（`dataflow-io-streaming`）。Workflows（Google Cloud のワークフロー サービス）と Managed Airflow・Orchestration Pipelines は別物で、「ワークフロー」は名前が衝突する。Spark の workflow template は本スキル（`spark-jobs-workflows`）
- `gcp-knowledge-catalog` — Knowledge Catalog・Data Lineage の閲覧と API。本スキルは Dataflow / Spark / Managed Airflow で lineage を有効にする設定ページ
- `gcp-databases-relational` — Datastream のソースとなる Cloud SQL / AlloyDB / Spanner 本体。本スキルは Datastream 側のソース設定（`datastream`）
- `gcp-databases-nosql` — Bigtable・Firestore・Memorystore 本体
- `gcp-storage` — Cloud Storage のバケット・Storage Transfer Service。本スキルは Cloud Storage コネクタ（`spark-connectors-bigquery`）と Managed Airflow の環境バケットの扱い（`airflow-dags`）
- `gcp-gke` — GKE クラスタ。Managed Airflow の環境は GKE 上で動くが、本スキルは KubernetesPodOperator と環境の設定（`airflow-operators-integrations`）。GKE 上の Spark は `spark-overview-clusters/key-concepts.md` の概要のみ
- `gcp-compute` — Compute Engine VM・Batch。本スキルは worker VM・クラスタのマシンタイプの設定（`dataflow-updates-autoscaling-workers`・`spark-cluster-scaling-compute`）
- `gcp-networking` — VPC・Shared VPC・Private Service Connect・VPC ピアリング・Cloud NAT・firewall のネットワーク側。本スキルは各プロダクトのネットワーク要件（`dataflow-security-monitoring`・`spark-serverless`・`data-fusion-instances-security`・`airflow-create-environments`）
- `gcp-security` — Cloud KMS の鍵（CMEK）・Secret Manager・VPC Service Controls の境界。本スキルは各プロダクト側の CMEK・VPC Service Controls の設定ページ
- `gcp-foundation` — IAM・サービス アカウント・Workload Identity Federation・Organization Policy・課金・クォータ。本スキルは各プロダクトのロールの機械生成ページとガイド
- `gcp-observability` — Cloud Logging・Cloud Monitoring・アラート。本スキルは各プロダクトのモニタリング画面と指標のガイド（`dataflow-security-monitoring`・`airflow-security-networking-troubleshooting`）
- `gcp-iac` — Infrastructure Manager・Terraform・Config Connector。Terraform での環境作成は本スキルに収録していない
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリ共通パターン。本スキルは各ガイド内のコード
- `gcp-cli` — gcloud 全般のインストール・設定・認証・出力フォーマット
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- Apache Beam / Apache Spark / Apache Airflow / Apache Flink / Hadoop の OSS 本体 — 対象外。Google Cloud 側の使い方（Dataflow・Managed Service for Apache Spark・Managed Airflow 上での設定と運用）だけを扱う

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金（取得していない）。各プロダクトの公式の料金ページで確認する
- OSS 本体のドキュメント（Apache Beam の API 全般・Spark の API・Airflow の operator 全般・Flink）
- 「`managedflink`（BigQuery Engine for Apache Flink）」のガイド・gcloud・REST（IAM ページだけ）
- 「`dataprocessing`（Customer Usage Data Processing）」「`dataprocrm`（Managed Service for Apache Spark Resource Manager）」のガイド・gcloud・REST（IAM ページだけ）
- Managed Airflow の Gen 2 / Legacy Gen 1 のガイド本文（版の比較は `composer-versioning-overview.md`）
- Dataflow SQL（終了）、Dataflow のチュートリアルと Java / Go のパイプライン例の詳細
- Java / C# / PHP / C++ / Ruby の SDK 固有の手順、Console の操作手順（各ページの Notes に省略した形式を記載）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-12-26（Data Fusion 6.11.2 の追従で変更したページ。該当ページは Notes の `Source:` 行に日付を持つ）、2026-11-28（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-12-24（一部のページの追記・再取得・版の例の更新。該当ページは Notes の `Source:` 行に日付を持ち、ページ全体の取得日 2026-11-28 と混在する）、2026-11-28（gcloud 593.0.0 の help の機械生成ページ）、2026-12-23（gcloud 596.0.1 の help の機械生成ページ）、2026-11-14 / 2026-12-23（機械生成の IAM roles-permissions と Discovery document）。REST は `google-api-python-client` v2.202.0 / v2.204.1 同梱の Discovery document
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM roles-permissions reference / Discovery document）。他の 21 カテゴリは公式ガイド由来の手書き
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0（`datafusion` / `datapipelines` / `metastore`）と v2.204.1（`composer` / `dataflow` / `dataproc` / `datastream`）、IAM の取得日 2026-11-14（`dataprocessing` / `dataprocrm` / `datastream` / `managedflink` / `metastore`）と 2026-12-23（`composer` / `dataflow` / `datafusion` / `datapipelines` / `dataproc`）が混在する
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA の無いコマンドは 1 トラック分の `--help` の EXAMPLES、無ければ SYNOPSIS から作った最小の例も）。`data-fusion`・`datapipelines`・`orchestration-pipelines` は beta のみ
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に理由を残す。gcloud help の例の誤りを直したものは、生成ページの Notes に `Corrected from the official docs:` と記す
- 非推奨・終了（references で確認したもの）:
  - Managed Airflow の Legacy Gen 1 と Gen 2 の 2.0.x は 2026-09-15 に planned end of life。2026-12-24 の再取得でもページは未来形のまま（`airflow-overview-versions/composer-versioning-overview.md`）。製品全体の終了ではない
  - Managed Airflow の Gen 2 は 2027 年 4 月より後に新版なし。一部の 5 リージョンでは Gen 2 を新規作成できない（上の「非推奨・終了」）
  - Dataflow の NVIDIA T4 / P4 GPU は 2027-08-01 に End of Life（`dataflow-overview-beam-pipelines/service-options.md`）
  - Dataproc Metastore の Hive Metastore 1.2.2 / 2.2.0 は非推奨（`dataproc-metastore/version-policy.md`）
- 非推奨・終了のうち、Dataflow SQL（2024-07-31 非推奨・2025-01-31 終了）は references 本文に専用ページが無い。必要なときは公式の deprecations ページ（https://docs.cloud.google.com/dataflow/docs/deprecations ）を確認する
- 新しいフラグ・機能は `gcloud help` と公式 reference で確認する
