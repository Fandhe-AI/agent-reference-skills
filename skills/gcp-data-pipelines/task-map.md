# gcp-data-pipelines: タスク → カテゴリ マッピング（手書きガイド）

SKILL.md から分けた。「タスク → カテゴリ マッピング」表のうち、手書きガイド（概念・手順）のカテゴリの行。gcloud・IAM・REST の行は SKILL.md にある。

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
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
