---
name: gcp-data-pipelines
description: >
  Google Cloud (GCP) のデータパイプライン基盤 (Dataflow / Managed Service for Apache Spark (旧 Dataproc) / Managed Airflow (旧 Cloud Composer) / Data Fusion / Datastream / Dataproc Metastore)。Apache Beam・Flex Template・PySpark・Serverless for Apache Spark・DAG・CDC・Orchestration Pipelines、gcloud dataflow / dataproc / composer。Dataflow SQL 終了、Airflow Legacy Gen 1 の終了予定。BigQuery は gcp-bigquery。
user-invocable: false
---

# gcp-data-pipelines

Google Cloud (GCP) のデータパイプライン（バッチ / ストリーミング処理・Spark / Hadoop・ワークフロー オーケストレーション・CDC レプリケーション・Hive メタストア）系スキル。Dataflow（Apache Beam パイプライン・pipeline options・Flex Template / classic template・Google 提供 template・Data Pipelines・managed I/O・BigQuery / Pub/Sub / Kafka の読み書き・exactly-once・Streaming Engine・update / drain / cancel・Horizontal Autoscaling・Dataflow Prime・FlexRS・worker VM・custom container・サービス アカウント・CMEK・ネットワーク・モニタリング・lineage）、Managed Service for Apache Spark（旧 Dataproc。クラスタ・autoscaling・secondary worker・Enhanced Flexibility Mode・ジョブ・workflow template・Serverless for Apache Spark の batch / session / premium tier・IAM・ネットワーク・CMEK・Cloud Storage / BigQuery コネクタ・Spark stored procedure・Spark lineage）、Managed Airflow（旧 Cloud Composer。Gen 3 の環境作成・更新・アップグレード・スケーリング・DAG の作成 / テスト / スケジュール・Python 依存関係・Airflow connection・KubernetesPodOperator・Dataflow / Spark 連携・アクセス制御・VPC Service Controls・モニタリング・トラブルシューティング）、Orchestration Pipelines（YAML DSL・Managed Airflow をランナーにしたデプロイ）、Cloud Data Fusion（インスタンス・ネットワーク・セキュリティ・Studio / Wrangler・プラグイン・macro・compute profile・Transformation Pushdown・Replication）、Datastream（MySQL / PostgreSQL のソース・接続プロファイル・stream・BigQuery 宛先）、Dataproc Metastore（Hive metastore・サービス作成・メタデータの import / export / backup・federation）を扱う。加えて gcloud 8 グループ・REST（Discovery）7 API・IAM 14 ファイルを収録する。

分割投入中: 以下の収録範囲と機械生成の層は完成形の内容。分割投入中のため、未投入のカテゴリ（一覧は「タスク → カテゴリ マッピング」の表の直後。gcloud のグループ単位の未投入分もそこに載せる）は後続 PR で追加する。現時点で収録済みのカテゴリは下記のツリーとマッピング表のもの。未投入の機能は、投入までは公式ドキュメント（https://docs.cloud.google.com/ ）を引く。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 名前の対応（旧名を併記して検索する）

- **Managed Service for Apache Spark** = 旧 Dataproc / Dataproc on Compute Engine / Dataproc Serverless。release notes での新名の初出は 2026-04-02、console 統合の告知は 2026-04-03。gcloud は `gcloud dataproc`、API は `dataproc.googleapis.com`、ロールは `roles/dataproc.*` のまま。ガイドや生成ページでは新旧どちらの名前も出る
- **Managed Service for Apache Airflow**（"Managed Airflow"）= 旧 Cloud Composer。Gen 3 / Gen 2 / Legacy Gen 1 は旧 Cloud Composer 3 / 2 / 1。改称の告知は 2026-04-15。gcloud は `gcloud composer`、API は `composer.googleapis.com` のまま
- **改称していないもの**: Dataflow（Apache Beam）、Dataproc Metastore、Cloud Data Fusion、Datastream、Orchestration Pipelines、Data Pipelines

## 非推奨・終了（原文のまま、範囲を限る）

- **Managed Airflow の Legacy Gen 1 と Gen 2 の 2.0.x**: 2026-09-15 に planned end of life。Legacy Gen 1 の原文は「On **September 15, 2026** , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them.」。取得時点（2026-11-28）のページはまだ未来形で書かれている。製品全体の終了ではなく、Gen 3 は対象外。Gen 2 の 2.1.x 以降も対象外（`airflow-overview-versions/composer-versioning-overview.md`・`airflow-create-environments/create-environments.md`）。本スキルのガイドは Gen 3 が中心で、Gen 2 / Legacy Gen 1 のガイド本文は収録しない
- **Dataflow の NVIDIA T4 / P4 GPU**: 2027-08-01 に End of Life（`dataflow-overview-beam-pipelines/service-options.md` の `worker_accelerator`）。**Dataflow SQL** は 2024-07-31 に非推奨、2025-01-31 に終了。この告知は公式の deprecations ページ（https://docs.cloud.google.com/dataflow/docs/deprecations ）に基づき、references 本文には専用ページがない（Dataflow SQL のガイドは収録しない）
- **Dataproc Metastore の Hive Metastore 1.2.2 / 2.2.0**: 非推奨で、これらの版ではサービスを新規作成できない。既存サービスは動作を続ける（`dataproc-metastore/version-policy.md` の Notes。同ページの本文の対応表には両版が載っており、release notes との食い違いを Notes に記載）
- **Datastream の API v1alpha1**: 非推奨で、v1 が GA（機械生成の REST リファレンス `references/rest/` の Datastream API のページの Notes に公式の原文を引用）。新しいコードは v1 を使う

## ディレクトリ構成

```text
skills/gcp-data-pipelines/
  SKILL.md
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0、取得 2026-11-28
      README.md
      dataflow/                   # jobs・flex-template・snapshots・yaml・logs・metrics・config-store-settings
        README.md
        dataflow-<group>.md
      dataproc/                   # clusters・jobs・batches・sessions・session-templates・workflow-templates・autoscaling-policies・node-groups・operations
        README.md
        dataproc-<group>.md
      metastore/                  # services・federations・locations・operations
        README.md
        metastore-<group>.md
      composer/                   # environments・operations
        README.md
        composer-<group>.md
      datastream/                 # streams・connection-profiles・private-connections・routes・objects・locations・operations
        README.md
        datastream-<group>.md
      datapipelines/              # Data Pipelines（pipeline、beta のみ）
        README.md
        datapipelines-<group>.md
      data-fusion/                # Cloud Data Fusion（instances・operations・IAM policy。beta のみ）
        README.md
        data-fusion-<group>.md
      orchestration-pipelines/    # Orchestration Pipelines（init・validate・deploy・list・trigger・runs 等。beta のみ）
        README.md
        orchestration-pipelines-<group>.md
    iam/                          # 機械生成: IAM roles-permissions reference
      README.md
      <service>.md                # composer-1/2/3・dataflow-1/2/3・datafusion・datapipelines・dataproc・dataprocessing・dataprocrm・datastream・managedflink・metastore
    rest/                         # 機械生成: Discovery 由来のメソッド表
      README.md
      <api>/
        README.md                 # composer / dataflow / datafusion / datapipelines / dataproc / datastream / metastore
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ（分割投入中: 収録済みは composer / dataflow / datafusion / datapipelines）
      README.md
      <api>/
        README.md                 # rest/ と同じ 7 API
        <api>.md
    dataflow-overview-beam-pipelines/        # Dataflow の概要・Beam プログラミング モデル・パイプラインの作成 / デプロイ / ライフサイクル・pipeline options・service options
      README.md
      <page>.md
    dataflow-templates-data-pipelines/       # Flex / classic template・Google 提供 template・template の UDF・Data Pipelines
      README.md
      <page>.md
    dataflow-io-streaming/                   # managed I/O・BigQuery / Pub/Sub / Kafka の読み書き・exactly-once・Streaming Engine
      README.md
      <page>.md
    dataflow-updates-autoscaling-workers/    # 更新・停止・Horizontal Autoscaling・Dataflow Prime・worker VM・custom container・FlexRS
      README.md
      <page>.md
    dataflow-security-monitoring/            # サービス アカウント・アクセス制御・ネットワーク・CMEK・モニタリング・job graph・lineage
      README.md
      <page>.md
    spark-overview-clusters/                 # Spark のデプロイ モデル・クラスタの作成 / 管理・プロパティ・版・init action・コンポーネント・HA
      README.md
      <page>.md
    spark-cluster-scaling-compute/           # autoscaling・手動スケーリング・secondary worker・EFM・マシンタイプ・ブート ディスク
      README.md
      <page>.md
    spark-jobs-workflows/                    # ジョブの送信・ライフサイクル・再起動・workflow template・スケジュール・lineage
      README.md
      <page>.md
    spark-serverless/                        # Serverless for Apache Spark の batch / session・tier・プロパティ・ネットワーク・サービス アカウント
      README.md
      <page>.md
    spark-security-iam-networking/           # Spark の IAM・principal・サービス アカウント・ネットワーク・CMEK・個人認証
      README.md
      <page>.md
    spark-connectors-bigquery/               # Cloud Storage / BigQuery コネクタ・Spark stored procedure・BigQuery の Spark 接続
      README.md
      <page>.md
    airflow-overview-versions/               # Managed Airflow の概要・アーキテクチャ・版・クイックスタート・更新・アップグレード・スケーリング
      README.md
      <page>.md
    airflow-create-environments/             # 環境の作成（スケール / 耐障害性 / ネットワーク / 設定）・削除
      README.md
      <page>.md
    airflow-dags/                            # DAG の作成・管理・スケジュール・テスト・Python 依存関係・Airflow connection
      README.md
      <page>.md
    airflow-operators-integrations/          # KubernetesPodOperator・Dataflow / Spark の起動・BigQuery からの DAG スケジュール
      README.md
      <page>.md
    airflow-security-networking-troubleshooting/  # アクセス制御・セキュリティ・VPC Service Controls・lineage・モニタリング・トラブルシューティング
      README.md
      <page>.md
    orchestration-pipelines/                 # Orchestration Pipelines の概要・ランナー環境・デプロイ・管理・DSL リファレンス
      README.md
      <page>.md
    data-fusion-instances-security/          # Data Fusion の概要・インスタンス・版・ネットワーク・Private Service Connect・IAM・CMEK・アップグレード
      README.md
      <page>.md
    data-fusion-pipelines-replication/       # Studio / Wrangler・プラグイン・パイプラインの実行・macro・クラスタ / compute profile・Pushdown・Replication
      README.md
      <page>.md
    datastream/                              # Datastream の概要・ソース・接続プロファイル・stream・BigQuery 宛先
      README.md
      <page>.md
    dataproc-metastore/                      # Dataproc Metastore の概要・サービス作成・クラスタ接続・メタデータの import / export / backup・federation
      README.md
      <page>.md
```

`references/gcloud/` が担当する gcloud グループ（8）: `dataflow` / `dataproc` / `metastore` / `composer` / `datastream` / `datapipelines` / `data-fusion` / `orchestration-pipelines`。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA の無いコマンドは 1 トラック分の `--help` の EXAMPLES、無ければ SYNOPSIS から作った最小の例も載せる。各ページ冒頭に明記）。

- `data-fusion` と `orchestration-pipelines` は beta のみのグループ（`datapipelines` も beta のみ）。ページに載るのは NAME と SYNOPSIS、`gcloud beta <command> --help` の EXAMPLES（help に EXAMPLES が無いコマンドは SYNOPSIS から作った最小の例を Adapted で付ける）と、多くのページでは FLAGS から作った `## Options / Props` の表。フラグの詳細は `gcloud beta <command> --help` で確認する
- `dataflow` に SQL 用のコマンド グループは無い（Dataflow SQL は終了済み）
- `gcloud dataproc` は Managed Service for Apache Spark（旧 Dataproc）のグループで、cluster・job・batch・session・workflow-template 等をまとめて持つ。グループ名は改称後も変わらない
- `gcloud composer` は Managed Airflow（旧 Cloud Composer）のグループ
- `gcloud orchestration-pipelines` は `gcloud beta orchestration-pipelines`（init / validate / deploy 等）。ガイドは `orchestration-pipelines/README.md`

`references/rest/` `references/rest-schemas/` の API（7）: `composer` / `dataflow` / `datafusion` / `datapipelines` / `dataproc` / `datastream` / `metastore`。各 `<api>.md` 冒頭の Versions 行で版を確認する（分割投入中: REST メソッド（`rest/`）は上記の全 API を収録済み、メッセージ型（`rest-schemas/`）は `composer` / `dataflow` / `datafusion` / `datapipelines` のみ収録済み）。

- `datafusion`（REST）と `data-fusion`（gcloud グループ）は表記が異なる
- `managedflink`（BigQuery Engine for Apache Flink）・`dataprocrm`・`dataprocessing` は Discovery document が無く REST ページを持たない。IAM ページだけがある

`references/iam/` のファイル（14）: `composer-1` / `composer-2` / `composer-3`（Managed Airflow）・`dataflow-1` / `dataflow-2` / `dataflow-3`・`datafusion`・`datapipelines`・`dataproc`（Managed Service for Apache Spark）・`dataprocessing`（Customer Usage Data Processing）・`dataprocrm`（Managed Service for Apache Spark Resource Manager）・`datastream`・`managedflink`（BigQuery Engine for Apache Flink）・`metastore`。

- 権限の数が多いサービスは `-1` `-2` `-3` に分割されている（Managed Airflow・Dataflow）。末尾の番号は、ロール一覧と権限索引の続き
- `managedflink` は IAM ページだけで、製品のガイド・gcloud・REST は収録していない

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/README.md` からグループの README（例: `references/gcloud/dataflow/README.md`）→ グループページ・コマンドページを引く。GA は help の verbatim、alpha / beta は NAME と SYNOPSIS（GA の無いコマンドは EXAMPLES か SYNOPSIS から作った最小の例も）なので、フラグの詳細が要るときは `gcloud alpha|beta <command> --help` を使う。`data-fusion` と `orchestration-pipelines` は beta のみ
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/README.md` の索引で収録済みの API を確認し、その `references/rest-schemas/<api>/README.md`。`<api>` は上記 7 API。Managed Service for Apache Spark は `dataproc`、Managed Airflow は `composer`、Data Fusion は `datafusion`
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く。ロール ID（例: `roles/dataflow.developer`・`roles/dataproc.editor`・`roles/composer.worker`・`roles/datafusion.admin`・`roles/datastream.admin`・`roles/metastore.editor`）で `references/iam/` 配下を grep して該当ファイルを特定する。Managed Airflow と Dataflow は `-1` `-2` `-3` に分かれる。`roles/dataproc.*` は `dataproc.md`
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. Dataflow は 5 カテゴリ、Managed Service for Apache Spark は 6、Managed Airflow は 5、Data Fusion は 2、残りは 1 プロダクト 1 カテゴリ（Orchestration Pipelines・Datastream・Dataproc Metastore）。Dataflow は概要・template・I/O・更新とスケーリング・セキュリティのどれか、Spark は Serverless かクラスタか・ジョブか・セキュリティか・コネクタか、Managed Airflow は環境か・DAG か・連携か・運用かで選ぶ
6. 新旧の名前で引くとき: 旧 Dataproc → `spark-*`、旧 Cloud Composer → `airflow-*`。ガイド内でも新旧どちらの表記も出る
7. 非推奨・終了を確認するときは `airflow-overview-versions/composer-versioning-overview.md`（Managed Airflow の版と終了予定）、`dataflow-overview-beam-pipelines/service-options.md`（GPU の End of Life）、`dataproc-metastore/version-policy.md`（Hive の版）、`data-fusion-instances-security/version-support-policy.md`（Data Fusion の版）を引く

`samples/` と `scripts/` は本スキルに無い。コマンドは `references/gcloud/` と各ガイドのコードブロックを引く。

分割投入中: `references/rest-schemas/` は `composer` / `dataflow` / `datafusion` / `datapipelines` のみ収録済みで、`dataproc` / `datastream` / `metastore` は後続 PR で投入する。それまで未収録のメッセージ型は、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、各 API の公式 REST リファレンスを引く。

## タスク → カテゴリ マッピング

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
| Dataflow の概要・Apache Beam のプログラミング モデル・Python パイプラインの作成・デプロイ・パイプラインのライフサイクル（fusion・並列処理）・pipeline options / service options・Beam SDK の版 | dataflow-overview-beam-pipelines | [references/dataflow-overview-beam-pipelines/README.md](references/dataflow-overview-beam-pipelines/README.md) |
| Flex Template のビルドと実行・classic template の実行・Google 提供 template の一覧・template の UDF（JavaScript / Python）・Dataflow Data Pipelines（定期実行） | dataflow-templates-data-pipelines | [references/dataflow-templates-data-pipelines/README.md](references/dataflow-templates-data-pipelines/README.md) |
| Dataflow の managed I/O・BigQuery の読み書き・Pub/Sub の読み取り・Kafka の読み取り・exactly-once 処理・Streaming Engine | dataflow-io-streaming | [references/dataflow-io-streaming/README.md](references/dataflow-io-streaming/README.md) |
| 実行中ジョブの更新・停止（cancel / drain）・Horizontal Autoscaling・Dataflow Prime・worker VM の設定・custom container・FlexRS | dataflow-updates-autoscaling-workers | [references/dataflow-updates-autoscaling-workers/README.md](references/dataflow-updates-autoscaling-workers/README.md) |
| Dataflow のサービス アカウント・IAM ロール・ネットワーク（Shared VPC）・CMEK・モニタリング画面・job graph・data lineage | dataflow-security-monitoring | [references/dataflow-security-monitoring/README.md](references/dataflow-security-monitoring/README.md) |
| Spark のデプロイ モデル（Serverless / クラスタ / GKE）・クラスタの作成と更新・クラスタ プロパティ・イメージの版・init action・コンポーネント・Component Gateway・HA クラスタ・スケジュール削除 | spark-overview-clusters | [references/spark-overview-clusters/README.md](references/spark-overview-clusters/README.md) |
| autoscaling policy・手動スケーリング・secondary worker（Spot / preemptible）・Enhanced Flexibility Mode・マシンタイプ・ブート ディスク | spark-cluster-scaling-compute | [references/spark-cluster-scaling-compute/README.md](references/spark-cluster-scaling-compute/README.md) |
| Spark / PySpark ジョブの送信・ジョブの状態・再起動・workflow template（パラメータ化・スケジュール・Managed Airflow からの実行）・ジョブのトラブルシューティング・Spark lineage | spark-jobs-workflows | [references/spark-jobs-workflows/README.md](references/spark-jobs-workflows/README.md) |
| Serverless for Apache Spark の batch ワークロード・interactive session・tier（Lightning Engine）・Spark プロパティ・autoscaling・VPC 要件・サービス アカウント・Spark Connect クライアント | spark-serverless | [references/spark-serverless/README.md](references/spark-serverless/README.md) |
| Spark の IAM ロール・principal（Service Agent と VM サービス アカウント）・ネットワーク・CMEK・個人認証・セキュリティのベスト プラクティス | spark-security-iam-networking | [references/spark-security-iam-networking/README.md](references/spark-security-iam-networking/README.md) |
| Cloud Storage コネクタ・BigQuery コネクタ（spark-bigquery-connector）・BigQuery の Spark stored procedure・Spark 接続・BigQuery notebook の PySpark | spark-connectors-bigquery | [references/spark-connectors-bigquery/README.md](references/spark-connectors-bigquery/README.md) |
| Managed Airflow（Gen 3）の概要・環境アーキテクチャ・版の比較（Gen 3 / Gen 2 / Legacy Gen 1）・クイックスタート・環境の更新とアップグレード・スケーリング | airflow-overview-versions | [references/airflow-overview-versions/README.md](references/airflow-overview-versions/README.md) |
| 環境の作成（サービス アカウント・環境サイズ・high resilience・ネットワーク・環境変数・メンテナンス ウィンドウ）・環境の削除 | airflow-create-environments | [references/airflow-create-environments/README.md](references/airflow-create-environments/README.md) |
| DAG の作成・管理（バケットへの追加と削除）・スケジュールとトリガー・テスト・Python 依存関係のインストール・Airflow connection と Secret Manager | airflow-dags | [references/airflow-dags/README.md](references/airflow-dags/README.md) |
| KubernetesPodOperator と Secret / ConfigMap・DAG から Dataflow を起動・DAG から Spark ワークロードを実行・BigQuery のスケジューリング画面からの DAG 操作 | airflow-operators-integrations | [references/airflow-operators-integrations/README.md](references/airflow-operators-integrations/README.md) |
| Managed Airflow のアクセス制御・セキュリティ機能・VPC Service Controls・data lineage 連携・モニタリング・DAG のトラブルシューティング | airflow-security-networking-troubleshooting | [references/airflow-security-networking-troubleshooting/README.md](references/airflow-security-networking-troubleshooting/README.md) |
| Orchestration Pipelines の概要・ランナー環境（Managed Airflow）・`gcloud beta orchestration-pipelines` によるデプロイと管理・YAML DSL（action・engine・framework） | orchestration-pipelines | [references/orchestration-pipelines/README.md](references/orchestration-pipelines/README.md) |
| Data Fusion の概要・インスタンス作成（public / private / Private Service Connect）・版と サポート期間・IAM・サービス アカウント・CMEK・アップグレード・セキュリティ | data-fusion-instances-security | [references/data-fusion-instances-security/README.md](references/data-fusion-instances-security/README.md) |
| Data Fusion のパイプライン作成・Studio / Wrangler・プラグイン・パイプラインの実行とスケジュール・macro・クラスタと compute profile・Transformation Pushdown・Replication（CDC）・トラブルシューティング | data-fusion-pipelines-replication | [references/data-fusion-pipelines-replication/README.md](references/data-fusion-pipelines-replication/README.md) |
| Datastream の概要・CDC の動作・MySQL / PostgreSQL ソース・接続プロファイル・stream の作成と実行・BigQuery 宛先 | datastream | [references/datastream/README.md](references/datastream/README.md) |
| Dataproc Metastore の概要・サービスの作成・エンドポイント プロトコル（Thrift / gRPC）・クラスタへの接続・メタデータの import / export / backup・federation・Hive の版・Lakehouse への移行 | dataproc-metastore | [references/dataproc-metastore/README.md](references/dataproc-metastore/README.md) |

後続 PR で投入するカテゴリ（分割投入中。投入後にツリーと上の表へ追加する）: `rest-schemas/dataproc` / `rest-schemas/datastream` / `rest-schemas/metastore`。収録済みのページは各カテゴリの README.md の索引で確認する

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

- 取得日: 2026-11-28（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-28（機械生成の gcloud 593.0.0 の help）、2026-11-14（機械生成の IAM roles-permissions と Discovery document）。REST は `google-api-python-client` v2.202.0 同梱の Discovery document
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 の help / IAM roles-permissions reference / Discovery document）。他の 21 カテゴリは公式ガイド由来の手書き
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA の無いコマンドは 1 トラック分の `--help` の EXAMPLES、無ければ SYNOPSIS から作った最小の例も）。`data-fusion` と `orchestration-pipelines` は beta のみ
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に理由を残す。gcloud help の例の誤りを直したものは、生成ページの Notes に `Corrected from the official docs:` と記す
- 非推奨・終了（references で確認したもの）:
  - Managed Airflow の Legacy Gen 1 と Gen 2 の 2.0.x は 2026-09-15 に planned end of life。取得時点のページは未来形のまま（`airflow-overview-versions/composer-versioning-overview.md`）。製品全体の終了ではない
  - Dataflow の NVIDIA T4 / P4 GPU は 2027-08-01 に End of Life（`dataflow-overview-beam-pipelines/service-options.md`）
  - Dataproc Metastore の Hive Metastore 1.2.2 / 2.2.0 は非推奨（`dataproc-metastore/version-policy.md`）
- 非推奨・終了のうち、Dataflow SQL（2024-07-31 非推奨・2025-01-31 終了）は references 本文に専用ページが無い。必要なときは公式の deprecations ページ（https://docs.cloud.google.com/dataflow/docs/deprecations ）を確認する
- 新しいフラグ・機能は `gcloud help` と公式 reference で確認する
