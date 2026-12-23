# gcp-data-pipelines: ディレクトリ構成（全一覧）

SKILL.md から分けた。ディレクトリ構成の完全版。カテゴリごとのページ名の型と、gcloud グループ・REST API・IAM ファイルの注記を含む。

```text
skills/gcp-data-pipelines/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  task-map.md                     # タスク → カテゴリ マッピング（手書きガイド。SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-28）/ 596.0.1（取得 2026-12-23）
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
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ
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

`references/rest/` `references/rest-schemas/` の API（7）: `composer` / `dataflow` / `datafusion` / `datapipelines` / `dataproc` / `datastream` / `metastore`。各 `<api>.md` 冒頭の Versions 行で版を確認する。

- `datafusion`（REST）と `data-fusion`（gcloud グループ）は表記が異なる
- `managedflink`（BigQuery Engine for Apache Flink）・`dataprocrm`・`dataprocessing` は Discovery document が無く REST ページを持たない。IAM ページだけがある

`references/iam/` のファイル（14）: `composer-1` / `composer-2` / `composer-3`（Managed Airflow）・`dataflow-1` / `dataflow-2` / `dataflow-3`・`datafusion`・`datapipelines`・`dataproc`（Managed Service for Apache Spark）・`dataprocessing`（Customer Usage Data Processing）・`dataprocrm`（Managed Service for Apache Spark Resource Manager）・`datastream`・`managedflink`（BigQuery Engine for Apache Flink）・`metastore`。

- 権限の数が多いサービスは `-1` `-2` `-3` に分割されている（Managed Airflow・Dataflow）。末尾の番号は、ロール一覧と権限索引の続き
- `managedflink` は IAM ページだけで、製品のガイド・gcloud・REST は収録していない
