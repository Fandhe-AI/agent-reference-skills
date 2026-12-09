---
name: aws-dynamodb
description: >
  AWS (Amazon Web Services) の Amazon DynamoDB 本体 (dynamodb) の GetItem・ExecuteStatement (PartiQL)・AttributeValue 等のデータ型、DynamoDB Streams API (dynamodb-streams) の DescribeStream・GetRecords・GetShardIterator・ListStreams・StreamRecord・ShardIteratorType・StreamViewType、DAX (dax) の CreateCluster・DescribeClusters・IncreaseReplicationFactor、dynamodb:・dax: アクション・リソース型・condition key、boto3 メソッド名・AWS CLI コマンド名。
user-invocable: false
---

# aws-dynamodb

AWS (Amazon Web Services) の Amazon DynamoDB 系スキル。DynamoDB 本体（`dynamodb`）・DynamoDB Streams（`dynamodb-streams`）・DAX（`dax`）の API operation とデータ型、`dynamodb:` / `dax:` の IAM アクションを収録する。

- 収録済み（DynamoDB 本体）: `dynamodb` モデルの 62 operation（入力・出力・エラー・IAM アクション・boto3 / CLI 名。PartiQL の `ExecuteStatement` 等を含む）とデータ型
- 収録済み（Streams・DAX）: Streams の operation 表とデータ型、`dax` の operation 21 件とデータ型
- 収録済み（IAM）: `dynamodb:` の IAM アクション 85 件（アクセスレベル・リソース型・condition key・ARN 形式・operation 対応・ポリシー例）と、別の行に `dax:` の IAM アクション 30 件（リソース型・condition key）
- 収録済み（ガイド第 1〜2 部）: Amazon DynamoDB Developer Guide の overview 12 ページ（概要・移行・入門・容量・DAX・データモデリング・運用・クォータ等）、アクセス手段・web service の setup・ExtendDB・DynamoDB local（デプロイ・usage notes・telemetry）・チュートリアル Step 1〜3
- 収録済み（ガイド第 3〜4 部）: チュートリアル Step 4〜6・Console-to-Code、How it works（cheat sheet・core components・DynamoDB API・データ型と命名規則・テーブルクラス・パーティション・SQL から NoSQL への対照・学習リソース）、読み取り整合性・読み書きの単位・オンデマンド / プロビジョンド容量モード・最大スループット・auto scaling（console / CLI / SDK）・reserved capacity・warm throughput・burst / adaptive capacity・容量モードの切り替え、SDK の概要とインターフェース・テーブルの基本操作・テーブルクラス・タグ付け
- 収録済み（ガイド第 5〜6 部）: グローバルテーブルの概要・core concepts・same-account / multi-account・MREC / MRSC・チュートリアル（console / CLI）・セキュリティ（IAM / KMS / service-linked role）・replica の disassociate・課金・バージョン（2019.11.21 / 2017.11.29 Legacy）と upgrade・ベストプラクティス、item 操作・item サイズ・式（属性名 / 値 / projection / update / 条件・フィルター）・TTL・Query / Scan・PartiQL（入門・データ型・SELECT / UPDATE / DELETE / INSERT・EXISTS / BEGINS_WITH / MISSING）
- 収録済み（ガイド第 7〜8 部）: PartiQL のトランザクション・バッチ・IAM ポリシー・関数（attribute_type / contains / size）・演算子、bulk put items（performance tier・入力形式・実行・出力と reconciliation・考慮事項とクォータ・ベストプラクティス）、secondary indexes（GSI・multi-attribute keys・オンライン操作と index key violation の検出・LSI）、ベクトルインデックス（概要・要件・セキュリティ・作成 / 検索・SearchConditionExpression・チュートリアル・同期・ベストプラクティス・ストレージ・容量監視・トラブルシューティング・グローバルテーブル）、トランザクション（TransactWriteItems / TransactGetItems・分離レベル・IAM・例）
- 収録済み（ガイド第 9〜10 部）: CDC の概要（Kinesis Data Streams と DynamoDB Streams の比較）、Kinesis Data Streams（入門・shard と metrics・IAM）、DynamoDB Streams（endpoint・有効化・TTL・タグ付け）、Kinesis adapter と KCL 1.x → 3.5.x+ の移行（rollback / rollforward・single table format・timestamp）、Lambda トリガー（チュートリアル 2 件・ベストプラクティス）、Apache Flink、DAX の仕組み（How it works・item cache / query cache・write-through）・cluster の構成要素・作成（console / AWS CLI / IPv6）・整合性モデル・DAX client（EC2 の準備・IAM ユーザーとポリシー・Node.js / Go / Python のサンプルと client 設定・既存アプリの改修）・cluster 管理・監視ツールと CloudWatch メトリクス・アラーム（CloudWatch alarm）・本番監視・CloudTrail・T3 / T2 burstable・アクセス制御（IAM）・保存時 / 転送時暗号化・service-linked role・アカウント間アクセス・サイジング
- 収録済み（ガイド第 11〜12 部）: データモデリング（item collection・single table / multiple table design の基礎・building blocks・schema design packages 6 件・リレーショナルデータのモデリング）、NoSQL Workbench（ダウンロード・data modeler の作成 / import / edit / sample data / access patterns / facets / aggregate view / export / commit・サンプルデータモデル・operation builder・PartiQL・API operations・テーブルの clone・CSV export）
- 収録済み（ガイド第 13 部）: バックアップと復元（PITR の有効化・recovery period・復元、オンデマンドバックアップの作成 / 復元 / 削除、IAM ポリシー例、課金、AWS Backup 連携の作成・コピー・復元・usage notes、DR 戦略の選び方）
- 収録済み（ガイド第 14 部）: セキュリティ（AWS managed policies・resource-based policies〔テーブル作成 / アタッチ / Streams / 削除・cross-account・Block Public Access・IAM アクション・例・考慮事項・ベストプラクティス〕・ABAC〔テーブル・Streams の有効化・使い方・例・トラブルシューティング〕・data protection・保存時暗号化〔仕組み・usage notes〕）
- 収録済み（ガイド第 15 部）: セキュリティの続き（暗号化テーブルの管理・ネットワーク間トラフィックのプライバシー・IAM〔概要・DynamoDB と IAM の連携・identity-based policy とポリシー例・トラブルシューティング〕・IAM 条件による fine-grained access control・web identity federation・compliance / resilience・インフラストラクチャセキュリティと VPC endpoint・PrivateLink〔DynamoDB / Streams / DAX〕・予防的ベストプラクティス）
- 収録済み（ガイド第 16 部）: 検知的セキュリティのベストプラクティス（CloudTrail・DynamoDB Streams・AWS Config・Security Hub CSPM）、監視（CloudWatch メトリクスの見方〔console / CLI〕・メトリクスとディメンション・CloudWatch アラームの作成・CloudTrail によるロギングとログエントリの例・Contributor Insights〔モード・ルール・グラフ・課金・入門・IAM と service-linked role〕）
- 収録済み（ガイド第 17 部）: ベストプラクティス（NoSQL 設計・Well-Architected Lens・コスト最適化 8 ページ・partition key / sort key・secondary index / GSI・大きな item と S3・時系列・多対多・Query / Scan・テーブル設計・グローバルテーブルの設計〔write mode・request routing〕）
- 収録済み（ガイド第 18 部）: ベストプラクティスの続き（グローバルテーブルの evacuation・容量計画・チェックリストと FAQ・control plane、conditional batch update・bulk 操作、並行更新〔バージョン管理・optimistic / pessimistic locking・distributed locking〕、課金と利用レポート、アカウント間のテーブル移行〔AWS Backup / S3 export・import〕、DAX の prescriptive guidance〔適性・client / cluster 設定・サイジング・デプロイ・運用・監視〕、PITR による復旧〔table restore。in-place rollback は同ページに統合〕）
- 収録済み（ガイド第 19〜20 部）: 他の AWS サービスとの連携（Cognito の資格情報、Redshift〔zero-ETL の前提・作成・表示・削除・制限、cross-account CMK、COPY〕、EMR / Hive〔external table・HiveQL・クエリ・native Hive / S3 / HDFS へのコピー・圧縮・非印字文字・チューニング〕、EMR 経由の S3 コピー、S3 import〔形式・検証・quota・ベストプラクティス〕/ export〔全体・増分・フィルター・出力形式〕、SageMaker Lakehouse zero-ETL、OpenSearch zero-ETL〔breaking change の扱い・ベストプラクティス〕、EventBridge、MSK）、エージェント型 AI（Strands / LangChain / LangGraph の checkpoint・memory、Bedrock）、Quotas / Constraints / quota の引き上げ
- 収録済み（ガイド第 21〜22 部）: トラブルシューティング（internal server errors・latency・throttling の診断と 4 種の解決ガイド〔key range / provisioned / account limits / on-demand maximum〕・GSI back-pressure・CloudWatch throttling metrics）、付録（ATS 証明書による SSL/TLS の接続トラブル・サンプルテーブルとデータ・Tic-Tac-Toe サンプル〔Boto・Step 1〜4〕・予約語・AWS SDK for Node.js 2.x の DAX サンプル）、レガシー機能（global tables version 2017.11.29 (Legacy) の仕組み・要件とベストプラクティス・作成チュートリアル〔console / CLI〕・監視〔ReplicationLatency / PendingReplicationCount〕・IAM、旧 low-level API 2011-12-05 の 13 件の操作〔BatchGetItem〜UpdateTable〕、legacy conditional parameters〔AttributesToGet / AttributeUpdates / ConditionalOperator / Expected / KeyConditions / QueryFilter / ScanFilter・条件の書き方〕）
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）を別スキルとして追加予定

`dynamodb:` プレフィックスの IAM ページは、`dynamodb`（本体）と `dynamodbstreams`（Streams）の両 SDK クライアントの operation を対応表に載せる（末尾の表の「SDK client」列）。

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物と、Amazon DynamoDB Developer Guide の Markdown twin）。

## ディレクトリ構成

```text
skills/aws-dynamodb/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    overview/                     # 手書きガイド: 概要・移行・入門・容量・DAX・データモデリング・運用・クォータ（README + 12 ページ）
    getting-started-with-dynamodb/ # 手書きガイド: アクセス・setup・ExtendDB・DynamoDB local・Step 1〜6・Console-to-Code（README + 18 ページ）
    how-it-works/                 # 手書きガイド: cheat sheet・core components・API・データ型・パーティション・SQL → NoSQL・学習リソース（README + 17 ページ）
    dynamodb-throughput-capacity/ # 手書きガイド: 読み取り整合性・容量モード・auto scaling・reserved capacity・warm throughput・burst / adaptive capacity（README + 15 ページ）
    working-with-tables/          # 手書きガイド: SDK インターフェース・テーブルの基本操作・テーブルクラス・タグ付け（README + 5 ページ）
    working-with-global-tables/   # 手書きガイド: グローバルテーブルの概念・チュートリアル・セキュリティ・disassociate・課金・バージョン・ベストプラクティス（README + 12 ページ）
    working-with-items/           # 手書きガイド: item 操作・item サイズ・式・TTL・Query / Scan・PartiQL（トランザクション・バッチ・IAM・関数・演算子を含む）（README + 34 ページ）
    working-with-bulk-put-items/  # 手書きガイド: bulk put items・secondary indexes（GSI・multi-attribute keys・オンライン操作・LSI）（README + 14 ページ）
    working-with-vector-indexes/  # 手書きガイド: ベクトルインデックス（SearchVectors・SearchConditionExpression・容量監視）・トランザクション（README + 12 ページ）
    working-with-streams/         # 手書きガイド: CDC・Kinesis Data Streams・DynamoDB Streams・Kinesis adapter と KCL 移行・Lambda トリガー・Flink（README + 17 ページ）
    in-memory-acceleration-with-dax/ # 手書きガイド: DAX の仕組み・cluster の作成と管理・整合性・DAX client（Node.js / Go / Python）・監視・アラーム・アクセス制御・暗号化・service-linked role・アカウント間アクセス・サイジング（README + 34 ページ）
    data-modeling/                # 手書きガイド: item collection・data modeling の基礎と building blocks・schema design packages（social network・gaming profile・complaint management・recurring payments・device status・online shop）・リレーショナルデータのモデリング（README + 13 ページ）
    nosql-workbench/              # 手書きガイド: NoSQL Workbench のダウンロード・data modeler・サンプルモデル・operation builder・PartiQL・clone・CSV export（README + 3 ページ）
    backup-and-restore/           # 手書きガイド: PITR・オンデマンドバックアップ・IAM・課金・AWS Backup 連携・DR 戦略（README + 16 ページ）
    security/                     # 手書きガイド: AWS managed policies・resource-based policies・BPA・cross-account・ABAC（テーブル / Streams）・data protection・保存時暗号化・暗号化テーブルの管理・identity-based policy 例・IAM 条件・web identity federation・VPC endpoint / PrivateLink・検知的ベストプラクティス（README + 56 ページ）
    monitoring-and-logging/       # 手書きガイド: CloudWatch メトリクス・ディメンション・アラーム・CloudTrail ログ・Contributor Insights（README + 8 ページ）
    best-practices/               # 手書きガイド: NoSQL 設計・Well-Architected Lens・コスト最適化・partition key / sort key・GSI・大きな item・時系列・多対多・Query / Scan・グローバルテーブルの設計・evacuation・チェックリスト・ロック戦略・課金・アカウント間移行・DAX の設計と運用・PITR 復旧（README + 45 ページ）
    using-dynamodb-with-other-aws-services/ # 手書きガイド: Cognito の資格情報・Redshift（zero-ETL・cross-account CMK・COPY）・EMR / Hive（external table・HiveQL・コピー・圧縮・チューニング）・EMR 経由の S3 コピー・S3 import / export・SageMaker・OpenSearch・EventBridge・MSK（README + 30 ページ）
    using-agentic-ai-with-dynamodb/ # 手書きガイド: エージェント型 AI（Strands / LangChain / LangGraph・Bedrock）・Quotas / Constraints / quota の引き上げ（README + 7 ページ）
    troubleshooting/              # 手書きガイド: internal server errors・latency・throttling の診断と解決ガイド・GSI back-pressure・CloudWatch throttling metrics（README + 11 ページ）
    appendix/                     # 手書きガイド: ATS 証明書の SSL/TLS・サンプルテーブルとデータ・Tic-Tac-Toe サンプル（Boto）・予約語・DAX の Node.js 2.x サンプル（README + 14 ページ）
    legacy-features/              # 手書きガイド: global tables 2017.11.29 (Legacy)・旧 API 2011-12-05・legacy conditional parameters（README + 26 ページ）
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      dax/                        # README（operation 一覧）・operations-1.md・shapes-1.md
      dynamodb/                   # README・operations-1.md〜operations-2.md（62 operation）・shapes-1.md〜shapes-2.md
      dynamodb-streams/           # README（operation 4）・operations-1.md・shapes-1.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      dynamodb.md                 # dynamodb: アクション・リソース型・condition key
      dax.md                      # dax: アクション・リソース型・condition key
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- Streams operation の入力・出力・エラー → `references/api/dynamodb-streams/README.md` から `operations-1.md` のアンカーへ。型の定義（`Record`・`StreamRecord`・`ShardIteratorType`・`StreamViewType` 等）は `shapes-1.md`
- DAX の operation（CreateCluster・DescribeClusters・UpdateCluster・IncreaseReplicationFactor 等）→ `references/api/dax/README.md` から `operations-1.md` のアンカーへ。型は `dax/shapes-1.md`。CLI 名は `aws dax ...`、boto3 の client は `dax`。各 operation の `IAM actions` 行に `dax:` アクションが載る（CreateCluster には `iam:PassRole` も付く）。`dax:` のアクション・リソース型・condition key は `references/iam-actions/dax.md`
- DynamoDB 本体のデータ型（`AttributeValue`・`KeySchemaElement`・`TableDescription`・`GlobalSecondaryIndex` 等）→ `references/api/dynamodb/README.md` から `shapes-1.md` / `shapes-2.md` へ。本体 operation の入力・出力・エラーは同 README から `operations-1.md` / `operations-2.md` のアンカーへ（CLI は `aws dynamodb ...`、boto3 client は `dynamodb`、HTTP は `awsJson1_0` の `X-Amz-Target`）。一部 operation の `IAM actions` 行には `dax:` アクションも併記される
- IAM ポリシーに書くアクション名（`dynamodb:GetItem`・`dynamodb:GetRecords` 等）・リソース ARN（table / index / stream）・condition key → `references/iam-actions/dynamodb.md`
- 手書きガイド（`overview/`・`getting-started-with-dynamodb/`・`how-it-works/`・`dynamodb-throughput-capacity/`・`working-with-tables/`・`working-with-global-tables/`・`working-with-items/`・`working-with-bulk-put-items/`・`working-with-vector-indexes/`・`working-with-streams/`・`in-memory-acceleration-with-dax/`・`data-modeling/`・`nosql-workbench/`・`backup-and-restore/`・`security/`・`monitoring-and-logging/`・`best-practices/`・`using-dynamodb-with-other-aws-services/`・`using-agentic-ai-with-dynamodb/`・`troubleshooting/`・`appendix/`・`legacy-features/`）のコードの無いページは、`Snippet taken from <URL>` の行の後に同スキルの関連ページの fence を借りている（verbatim）。DAX・クォータは入力の fence を verbatim で収録（クォータ・import validation・export output と `dax-creating-alarms` の account ID はプレースホルダーに置換、アラームの dimension 名は同ガイドの表に合わせて `ClusterId`）。`iam-actions/dynamodb.md` のポリシー例は IAM ユーザーガイドから（`dax.md` にポリシー例は無い）、`shapes-1.md` の JSON はモデルファイルの該当行から借りている
- `Generated example (not in the official docs)` は、モデルから組み立てた要求行（値を含まない）の注記。`dax/operations-1.md` のみにある（本体 operation の JSON 例はモデルの `smithy.api#examples` を verbatim）
- `not listed` は operation に対応する IAM アクションがドキュメントに無いことを示す

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| DynamoDB の概要・リレーショナル DB からの移行・入門・オンデマンド / プロビジョンド容量・読み書き・DAX の概要・データモデリング / NoSQL Workbench・バックアップ・セキュリティ・監視・ベストプラクティス・生成 AI 連携・クォータを知りたい | overview | [references/overview/README.md](references/overview/README.md) |
| DynamoDB local・ExtendDB・console / AWS CLI / API でのアクセス・web service の setup・Step 1〜6 のチュートリアル（作成・書き込み・読み取り・更新・クエリ・削除）・Console-to-Code を知りたい | getting-started-with-dynamodb | [references/getting-started-with-dynamodb/README.md](references/getting-started-with-dynamodb/README.md) |
| DynamoDB の cheat sheet・core components（テーブル・item・属性・主キー・インデックス）・データ型と命名規則・テーブルクラス・パーティション・SQL から NoSQL への対照（CREATE / INSERT / SELECT / UPDATE / DELETE と DynamoDB operation）・学習リソースを知りたい | how-it-works | [references/how-it-works/README.md](references/how-it-works/README.md) |
| 読み取り整合性（結果整合 / 強い整合）・RCU / WCU の消費・オンデマンド / プロビジョンド容量・最大スループット・auto scaling・reserved capacity・warm throughput・burst / adaptive capacity・容量モードの切り替えを知りたい | dynamodb-throughput-capacity | [references/dynamodb-throughput-capacity/README.md](references/dynamodb-throughput-capacity/README.md) |
| SDK のインターフェース（低レベル / ドキュメント / オブジェクト永続化）・テーブルの作成・describe・更新・削除・削除保護・テーブルクラスの選択・タグ付けを知りたい | working-with-tables | [references/working-with-tables/README.md](references/working-with-tables/README.md) |
| グローバルテーブル（MREC / MRSC・same-account / multi-account・作成チュートリアル・IAM / KMS 権限・replica の disassociate・課金・バージョンと upgrade・ベストプラクティス）を知りたい | working-with-global-tables | [references/working-with-global-tables/README.md](references/working-with-global-tables/README.md) |
| item の CRUD・item サイズ・式（projection / condition / update / key condition / filter）・TTL・Query / Scan とページネーション・PartiQL（SELECT / UPDATE / DELETE / INSERT・データ型・関数・演算子・トランザクション・バッチ・IAM ポリシー）を知りたい | working-with-items | [references/working-with-items/README.md](references/working-with-items/README.md) |
| bulk put items（S3 から既存テーブルへの一括書き込み・performance tier・入力形式・実行・出力・クォータ・ベストプラクティス）、secondary indexes（GSI・multi-attribute keys・オンライン操作・index key violation・LSI）を知りたい | working-with-bulk-put-items | [references/working-with-bulk-put-items/README.md](references/working-with-bulk-put-items/README.md) |
| ベクトルインデックス（SearchVectors・vector index の作成 / 削除・SearchConditionExpression・容量監視・トラブルシューティング）、トランザクション（TransactWriteItems / TransactGetItems・ClientRequestToken・分離レベル・`dynamodb:EnclosingOperation`）を知りたい | working-with-vector-indexes | [references/working-with-vector-indexes/README.md](references/working-with-vector-indexes/README.md) |
| Streams による変更データキャプチャ（Kinesis Data Streams と DynamoDB Streams の比較・Kinesis への streaming・shard と metrics・IAM）、DynamoDB Streams（endpoint・有効化・TTL・タグ付け）、Kinesis adapter と KCL 1.x → 3.5.x+ の移行（rollback / rollforward・single table format・timestamp）、Lambda トリガー（フィルタ・チュートリアル）、Apache Flink を知りたい | working-with-streams | [references/working-with-streams/README.md](references/working-with-streams/README.md) |
| DAX（DynamoDB Accelerator）の仕組み（item cache / query cache・write-through）・cluster の構成要素と作成（console / AWS CLI / IPv6）・整合性モデル・DAX client（EC2 準備・IAM・Node.js / Go / Python のサンプルと client 設定）・cluster 管理・監視メトリクス・アラーム・CloudTrail・アクセス制御（IAM）・暗号化・service-linked role・アカウント間アクセス・サイジング・T3 / T2 を知りたい | in-memory-acceleration-with-dax | [references/in-memory-acceleration-with-dax/README.md](references/in-memory-acceleration-with-dax/README.md) |
| item collection・single table / multiple table design・building blocks（composite sort key・sparse index・TTL・vertical partitioning・write sharding）・schema design packages（social network・gaming profile・complaint management・recurring payments・device status・online shop）・リレーショナルデータのモデリングを知りたい | data-modeling | [references/data-modeling/README.md](references/data-modeling/README.md) |
| NoSQL Workbench（ダウンロード・data model の作成 / import / commit・access patterns・facets・サンプルモデル・operation builder・PartiQL・テーブルの clone・CSV export）を知りたい | nosql-workbench | [references/nosql-workbench/README.md](references/nosql-workbench/README.md) |
| PITR（有効化・recovery period・復元）、オンデマンドバックアップ（作成 / 復元 / 削除）、バックアップの IAM ポリシー例、バックアップ課金、AWS Backup 連携（作成・コピー・復元・usage notes）、DR 戦略の選び方を知りたい | backup-and-restore | [references/backup-and-restore/README.md](references/backup-and-restore/README.md) |
| AWS managed policies（`AmazonDynamoDBFullAccess_v2`・`AmazonDynamoDBReadOnlyAccess`）、resource-based policies（テーブル作成 / アタッチ / Streams / 削除・cross-account・Block Public Access・対応 API・例・考慮事項）、ABAC（テーブル・Streams の有効化・タグ条件の例・トラブルシューティング）、保存時暗号化（AWS owned / managed / customer managed key・key policy・grants）、identity-based policy とポリシー例・IAM 条件（fine-grained access control）・web identity federation・VPC endpoint / PrivateLink・予防的ベストプラクティス・検知的ベストプラクティス（CloudTrail・AWS Config・Security Hub CSPM）を知りたい | security | [references/security/README.md](references/security/README.md) |
| CloudWatch メトリクスとディメンション（`ConsumedReadCapacityUnits`・`ThrottledRequests`・`SystemErrors` 等）、CloudWatch アラーム（console / CLI）、CloudTrail の control plane / data plane イベントとログエントリの例、Contributor Insights（accessed and throttled keys / throttled keys モード・ルール・IAM・service-linked role）を知りたい | monitoring-and-logging | [references/monitoring-and-logging/README.md](references/monitoring-and-logging/README.md) |
| NoSQL 設計の原則・Well-Architected Lens・コスト最適化（テーブル単位のコスト分析・容量モード・auto scaling 設定・テーブルクラス・未使用リソース・利用パターン・Streams・right-sizing）・partition key の設計と write sharding・データ投入・sort key・GSI（sparse index・集計・オーバーロード・sharding・レプリカ）・大きな item と S3・時系列・多対多（adjacency list）・Query / Scan・テーブル設計・グローバルテーブルの設計（write mode・request routing・evacuation・容量計画・チェックリストと FAQ）・control plane・conditional batch update と bulk 操作・並行更新（optimistic / pessimistic locking・distributed locking）・課金と利用レポートの UsageType・アカウント間のテーブル移行（AWS Backup / S3）・DAX の適性評価・client / cluster 設定・サイジング・デプロイ・運用・監視・PITR による復旧（table restore と in-place rollback、bp-pitr-recovery-table-restore に統合）を知りたい | best-practices | [references/best-practices/README.md](references/best-practices/README.md) |
| Cognito の資格情報（unauthenticated role・identity pool）、Redshift 連携（zero-ETL の前提・作成・表示・削除・制限、cross-account の CMK 権限、COPY コマンド）、EMR / Hive 連携（external table・HiveQL・クエリ・native Hive / S3 / HDFS へのコピー・圧縮・provisioned throughput / mappers のチューニング）、EMR 経由の S3 コピー、S3 import / export（形式・検証・出力形式）、SageMaker Lakehouse / OpenSearch zero-ETL、EventBridge、MSK を知りたい | using-dynamodb-with-other-aws-services | [references/using-dynamodb-with-other-aws-services/README.md](references/using-dynamodb-with-other-aws-services/README.md) |
| エージェント型 AI（Strands / LangChain / LangGraph の checkpoint・memory）、Quotas・Constraints・quota の引き上げを知りたい | using-agentic-ai-with-dynamodb | [references/using-agentic-ai-with-dynamodb/README.md](references/using-agentic-ai-with-dynamodb/README.md) |
| internal server errors（500・`SystemErrors`）・latency（`SuccessfulRequestLatency`）・throttling（`ThrottlingReasons`・key range / provisioned / account limits / on-demand maximum の解決ガイド・GSI back-pressure・CloudWatch throttling metrics）のトラブルシューティングを知りたい | troubleshooting | [references/troubleshooting/README.md](references/troubleshooting/README.md) |
| ATS 証明書による SSL/TLS 接続のトラブル・サンプルテーブル（ProductCatalog・Forum・Thread・Reply）とデータ・Tic-Tac-Toe サンプルアプリ（Boto・Elastic Beanstalk）・予約語・AWS SDK for Node.js 2.x の DAX サンプル（01〜06）を知りたい | appendix | [references/appendix/README.md](references/appendix/README.md) |
| 旧 global tables (2017.11.29 Legacy) の作成・監視・IAM、旧 low-level API 2011-12-05 の各操作の要求 / 応答、AttributesToGet / Expected / KeyConditions / QueryFilter / ScanFilter 等の旧条件パラメータと expression への置換を知りたい（現行 API の操作は `api` 行） | legacy-features | [references/legacy-features/README.md](references/legacy-features/README.md) |
| API 一覧から operation（DescribeStream・GetRecords・CreateCluster・GetItem 等）を探したい | api | [references/api/README.md](references/api/README.md) |
| Streams の GetRecords / GetShardIterator / DescribeStream / ListStreams の入力・出力・エラー・boto3 / CLI 名、StreamRecord・StreamViewType 等の型を知りたい | api (dynamodb-streams) | [references/api/dynamodb-streams/README.md](references/api/dynamodb-streams/README.md) |
| DAX の operation（CreateCluster・DescribeClusters・UpdateCluster 等）の入力・出力・エラー・boto3 / CLI 名・IAM アクション、Cluster・ParameterGroup 等の型を知りたい | api (dax) | [references/api/dax/README.md](references/api/dax/README.md) |
| DynamoDB 本体の item 操作・PartiQL・テーブル・バックアップ・エクスポート / インポート・TTL の operation（GetItem・Query・TransactWriteItems・ExecuteStatement・CreateTable・ImportTable 等）と型（AttributeValue・KeySchemaElement・TableDescription 等）を知りたい | api (dynamodb) | [references/api/dynamodb/README.md](references/api/dynamodb/README.md) |
| ポリシーに書く `dynamodb:*` / `dax:*` アクションのアクセスレベル・リソース型・ARN・condition key（`dynamodb:LeadingKeys` 等）、operation に必要な IAM アクションを知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- Redis・KV の他社サービスは `upstash`、Google Cloud の NoSQL は `gcp-databases-nosql`、Docker・Compose 自体は `docker`
- Lambda は `aws-lambda`、S3 は `aws-s3`、IAM は `aws-iam`、CloudFormation・Console-to-Code が出す CloudFormation は `aws-cloudformation`、CDK は `aws-cdk`（Google Cloud の IaC は `gcp-iac`）、CLI 全般は `aws-cli`、SDK は `aws-sdk-js` / `aws-sdk-python`
- Bedrock 経由の Claude Code は `anthropic-claude-code-deploy`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0、2026-11-30）。DynamoDB Streams は `models/dynamodb-streams/service/2012-08-10/dynamodb-streams-2012-08-10.json`、DAX は `models/dax/service/2017-04-19/dax-2017-04-19.json`、DynamoDB 本体は `models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json`
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。DAX operation と DynamoDB 本体 operation の `IAM actions` 行は `list_dynamodb.html` と `list_dax.html`、`iam-actions/dax.md` は `list_dax.html`（いずれも取得 2026-12-01）。ポリシー例は IAM ユーザーガイドの該当ページ（取得 2026-12-01、コードは MIT-0）
- 手書きガイド: Amazon DynamoDB Developer Guide（`https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/`）の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`、Apache-2.0）の `dynamodb/2012-08-10/service-2.json`・`dynamodbstreams/2012-08-10/service-2.json`・`dax/2017-04-19/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `dynamodb`・`dynamodbstreams`・`dax` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（手書きガイドの `references/overview/`・`references/getting-started-with-dynamodb/`・`references/how-it-works/`・`references/dynamodb-throughput-capacity/`・`references/working-with-tables/`・`references/working-with-global-tables/`・`references/working-with-items/`・`references/working-with-bulk-put-items/`・`references/working-with-vector-indexes/`・`references/working-with-streams/`・`references/in-memory-acceleration-with-dax/`・`references/data-modeling/`・`references/nosql-workbench/`・`references/backup-and-restore/`・`references/security/`・`references/monitoring-and-logging/`、`references/best-practices/`・`references/using-dynamodb-with-other-aws-services/`・`references/using-agentic-ai-with-dynamodb/`・`references/troubleshooting/`・`references/appendix/`・`references/legacy-features/`、`references/iam-actions/` と、`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（手書きガイド 22 カテゴリのコードと `references/iam-actions/` のポリシー例）は MIT-0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Topics リンク一覧・画像・動画リンクの省略、JavaScript / TypeScript・Python・Rust・AWS CLI 以外の言語タブの省略、callout の GitHub alert 化、`Snippet taken from` によるコードの転記、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
