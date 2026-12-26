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
- 収録済み（IAM）: `dynamodb:` の IAM アクション 85 件（アクセスレベル・リソース型・condition key・ARN 形式・operation 対応・ポリシー例）と、別の行に `dax:` の IAM アクション 30 件（リソース型・condition key・ポリシー例）
- 収録済み（ガイド第 1〜22 部）の各部の詳細（カテゴリごとのページ構成・収録範囲）は [coverage.md](coverage.md) を読む。ガイドの収録範囲を確かめたいとき・あるページがガイドに含まれるかを調べるときに引く
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）は別スキル

`dynamodb:` プレフィックスの IAM ページは、`dynamodb`（本体）と `dynamodbstreams`（Streams）の両 SDK クライアントの operation を対応表に載せる（末尾の表の「SDK client」列）。

参照本文は英語（Smithy モデル・Service Authorization Reference からの生成物と、Amazon DynamoDB Developer Guide の Markdown twin）。

## ディレクトリ構成

```text
skills/aws-dynamodb/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  coverage.md                     # 収録範囲の詳細（手書きガイド第 1〜22 部。SKILL.md から分離）
  task-map.md                     # タスク → カテゴリ マッピング（手書きガイド。SKILL.md から分離）
  references/
    overview/                     # 手書きガイド: 概要・移行・入門・容量・DAX・データモデリング・運用・クォータ・Glue Data Catalog / AWS Context（README + 13 ページ）
    getting-started-with-dynamodb/ # 手書きガイド: アクセス・setup・ExtendDB・DynamoDB local・Step 1〜6・Console-to-Code（README + 18 ページ）
    how-it-works/                 # 手書きガイド: cheat sheet・core components・API・データ型・パーティション・SQL → NoSQL・学習リソース（README + 17 ページ）
    dynamodb-throughput-capacity/ # 手書きガイド: 読み取り整合性・容量モード・auto scaling・reserved capacity・warm throughput・burst / adaptive capacity（README + 15 ページ）
    working-with-tables/          # 手書きガイド: SDK インターフェース・テーブルの基本操作・テーブルクラス・タグ付け（README + 5 ページ）
    working-with-global-tables/   # 手書きガイド: グローバルテーブルの概念・MREC / MRSC の整合性モード・チュートリアル・セキュリティ・disassociate・課金・バージョン・ベストプラクティス（README + 14 ページ）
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
- 手書きガイド（`overview/`・`getting-started-with-dynamodb/`・`how-it-works/`・`dynamodb-throughput-capacity/`・`working-with-tables/`・`working-with-global-tables/`・`working-with-items/`・`working-with-bulk-put-items/`・`working-with-vector-indexes/`・`working-with-streams/`・`in-memory-acceleration-with-dax/`・`data-modeling/`・`nosql-workbench/`・`backup-and-restore/`・`security/`・`monitoring-and-logging/`・`best-practices/`・`using-dynamodb-with-other-aws-services/`・`using-agentic-ai-with-dynamodb/`・`troubleshooting/`・`appendix/`・`legacy-features/`）のコードの無いページは、`Snippet taken from <URL>` の行の後に同スキルの関連ページの fence を借りている（verbatim）。DAX・クォータは入力の fence を verbatim で収録（クォータ・import validation・export output と `dax-creating-alarms` の account ID はプレースホルダーに置換、アラームの dimension 名は同ガイドの表に合わせて `ClusterId`）。`iam-actions/dynamodb.md` のポリシー例は IAM ユーザーガイドから、`dax.md` のポリシー例は DynamoDB 開発者ガイドから、`shapes-1.md` の JSON はモデルファイルの該当行から借りている
- `Generated example (not in the official docs)` は、モデルから組み立てた要求行（値を含まない）の注記。`dax/operations-1.md` のみにある（本体 operation の JSON 例はモデルの `smithy.api#examples` を verbatim）
- `not listed` は operation に対応する IAM アクションがドキュメントに無いことを示す

## タスク → カテゴリ マッピング

手書きガイド 22 カテゴリのタスク対応行は [task-map.md](task-map.md) にある。概念・手順・チュートリアル・運用・ベストプラクティス・トラブルシューティングを探すときは先にそちらを読む。API operation・データ型・IAM アクションの行は下表。

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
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
- IAM アクション・リソース型・condition key・operation と IAM アクションの対応: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）。DAX operation と DynamoDB 本体 operation の `IAM actions` 行は `list_dynamodb.html` と `list_dax.html`（取得 2026-12-01）、`iam-actions/dax.md` は `list_dax.html`（取得 2026-12-23）。ポリシー例は、`dynamodb.md` が IAM ユーザーガイドの該当ページ（取得 2026-12-01）、`dax.md` が DynamoDB 開発者ガイドの `DAX.cross-account-access`（取得 2026-12-24）（コードは MIT-0）
- 手書きガイド: Amazon DynamoDB Developer Guide（`https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/`）の Markdown twin、取得 2026-12-02（一部のページは 2026-12-24 または 2026-12-26、各ページの Source 行を参照。CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`、Apache-2.0）の `dynamodb/2012-08-10/service-2.json`・`dynamodbstreams/2012-08-10/service-2.json`・`dax/2017-04-19/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `dynamodb`・`dynamodbstreams`・`dax` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（手書きガイドの `references/overview/`・`references/getting-started-with-dynamodb/`・`references/how-it-works/`・`references/dynamodb-throughput-capacity/`・`references/working-with-tables/`・`references/working-with-global-tables/`・`references/working-with-items/`・`references/working-with-bulk-put-items/`・`references/working-with-vector-indexes/`・`references/working-with-streams/`・`references/in-memory-acceleration-with-dax/`・`references/data-modeling/`・`references/nosql-workbench/`・`references/backup-and-restore/`・`references/security/`・`references/monitoring-and-logging/`、`references/best-practices/`・`references/using-dynamodb-with-other-aws-services/`・`references/using-agentic-ai-with-dynamodb/`・`references/troubleshooting/`・`references/appendix/`・`references/legacy-features/`、`references/iam-actions/` と、`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（手書きガイド 22 カテゴリのコードと `references/iam-actions/` のポリシー例）は MIT-0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Topics リンク一覧・画像・動画リンクの省略、JavaScript / TypeScript・Python・Rust・AWS CLI 以外の言語タブの省略、callout の GitHub alert 化、`Snippet taken from` によるコードの転記、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
