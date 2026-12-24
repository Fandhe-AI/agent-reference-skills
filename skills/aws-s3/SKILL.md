---
name: aws-s3
description: >
  AWS (Amazon Web Services) のS3・S3 Control・S3 Files・S3 Tables・S3 Vectors API。型(NoSuchBucket・StorageClass・LifecycleRule)。GetObject・PutObject・ListObjectsV2・UploadPart・CreateFileSystem・CreateAccessGrant・CreateJob・PutPublicAccessBlock・CreateTable・PutVectors、IAMアクション(s3:/s3-object-lambda:/s3-outposts:/s3express:/s3files:/s3files-endpoint:/s3tables:/s3vectors:/sso:/iam:PassRole)、boto3・CLI(s3api/s3control)
user-invocable: false
---

# aws-s3

AWS (Amazon Web Services) の Amazon S3 系スキル。API モデル `s3-control`・`s3`・`s3files`・`s3tables`・`s3vectors` の全 operation・データ型と IAM アクションを収録する。

- 収録済み: `s3-control` と `s3`（全 115 operation）の operation・データ型・エラー型
- 収録済み: `s3files` 22・`s3vectors` 24、`s3tables` 64 operation
- 収録済み（IAM）: `s3:` の IAM アクション 183 件、`s3-object-lambda:`・`s3express:`・`s3files:`・`s3files-endpoint:`・`s3tables:`・`s3vectors:` のアクション・リソース型・condition key
- 収録済み（ガイド）: Amazon S3 User Guide の 21 カテゴリ
- 収録済み（ガイド）: Amazon S3 Developer Guide の 1 カテゴリ（s3-developer）
- 未収録: `s3-outposts:` の IAM

参照本文は英語。

## ディレクトリ構成

```text
skills/aws-s3/
  SKILL.md
  LICENSE.md
  references/
    overview/                # 概要・入門（README + 20）
    working-with-general-purpose-buckets/  # 汎用バケット（README + 25）
    working-with-objects/    # オブジェクト操作（README + 118）
    working-with-directory-buckets/  # ディレクトリバケット（README + 75）
    table-buckets/           # table バケット（README + 16）
    s3-tables-maintenance/   # S3 Tables のメンテナンス・名前空間（README + 10）
    tables/                  # テーブル・移行・タグ（README + 16）
    accessing-tables/        # テーブルへのアクセス・統合（README + 13）
    directly-ingest-data-into-s3-tables/  # Iceberg V3・replication・Aurora PostgreSQL 連携・PutRows（README + 18）
    security-for-s3-tables/  # S3 Tables の暗号化・アクセス管理（README + 10）
    logging-and-monitoring/  # S3 Tables の CloudTrail・server access logging・CloudWatch・EventBridge・Storage Lens（README + 40）
    s3-logging-and-monitoring/  # 汎用バケットの CloudTrail・server access logging・CloudWatch メトリクス・Event Notifications・EventBridge・Storage Lens・S3 Inventory（README + 93）
    working-with-s3-vectors-and-vector/  # S3 Vectors（README + 46）
    working-with-amazon-s3-files/  # S3 Files（README + 36）
    optimizing-performance/  # 性能ガイドライン・設計パターン（README + 1）
    hosting-a-static-website/  # 静的サイトホスティング・リダイレクト・CORS（README + 16）
    tagging-buckets/         # バケットタグ・ABAC（README + 5）
    access-control/          # IAM・認可・バケットポリシー（README + 87）
    security/                # データ保護・暗号化（SSE-S3 / SSE-KMS / Bucket Key / DSSE-KMS / SSE-C）・転送中の暗号化（TLS / PQ-TLS）・PrivateLink・コンプライアンス・レジリエンス・アクセス管理・データインベントリ（README + 30）
    data-protection/         # S3 Replication（CRR / SRR・RTC・Batch Replication・メトリクス）、Multi-Region Access Points、S3 Versioning の詳細・Object Lock・AWS Backup（README + 62）
    cost-optimization/       # 課金・使用状況レポート・ストレージクラス・Storage Class Analysis・S3 Intelligent-Tiering・Glacier アーカイブと復元・S3 Lifecycle・Lifecycle 設定要素 / フィルター / 競合 / 設定例（README + 29）
    s3-developer/            # Developer Guide: REST API・IPv6 / dual-stack・SDK 認証・redirect / routing・SigV4・POST Object・request ID・エラー応答・SigV2・POST フォーム / ポリシー・Select 応答・OPTIONS・lifecycle v1（README + 43）
    api/                     # 機械生成: Smithy モデル
      README.md
      s3-control/
      s3/
      s3files/
      s3tables/
      s3vectors/
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md
```

## 探索手順

1. 下記マッピング表でカテゴリを探す
2. そのカテゴリの README.md から目的のページを特定する
3. 該当ページを Read する

補足:
- operation の入出力・エラー → `references/api/<model>/README.md`、型は `shapes-N.md`
- `s3-control` の `CreateBucket`・`GetBucket`・`DeleteBucket`・`PutBucketPolicy`・`PutBucketVersioning` は Outposts バケット用。汎用・ディレクトリバケットは `s3/operations-1.md`・`s3/operations-3.md`
- `s3files` の `CreateAccessPoint`・`GetAccessPoint`・`ListAccessPoints`・`TagResource` は S3 Control の同名 operation とは別物（`TagResource` は `s3tables`・`s3vectors` にもありモデルごとに別物）
- `Generated example (not in the official docs)` の要求行はモデル由来。`s3` と `s3tables/operations-1.md` の例は Smithy の `examples`
- `s3tables` の `*StorageLensConfiguration` は S3 Control の同名 operation とは別物。`IAM actions` 行は Service Authorization Reference 由来（`not listed` は未記載）
- IAM のアクション・リソース ARN・condition key → `references/iam-actions/`（`s3:` のアクションは `s3-1.md` と `s3-2.md` に分かれ、`s3:PutBucketCORS` 以降とリソース型・condition key は `s3-2.md`）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| S3 の概要・入門、バケット種別、S3 Files、アクセス制御、セキュリティ、コスト、監視、性能、静的サイト、タグ | overview | [overview](references/overview/README.md) |
| 汎用バケットの命名・名前空間・作成・一覧 / 空 / 削除、Mountpoint（mount-s3）、Storage Browser、Transfer Acceleration、Requester Pays | working-with-general-purpose-buckets | [working-with-general-purpose-buckets](references/working-with-general-purpose-buckets/README.md) |
| オブジェクトのキー・メタデータ・タグ、S3 Metadata tables、アップロード・マルチパート、条件付き読み書き / 削除、コピー・ダウンロード、チェックサム、キー一覧、presigned URL、S3 Object Lambda、Batch Operations、S3 Select | working-with-objects | [working-with-objects](references/working-with-objects/README.md) |
| ディレクトリバケット（S3 Express One Zone）の作成・命名・endpoint・Local Zones・ポリシー・削除・import・Lifecycle、オブジェクト操作（append / rename）、SSE-KMS・CreateSession、アクセスポイント、タグ | working-with-directory-buckets | [working-with-directory-buckets](references/working-with-directory-buckets/README.md) |
| table バケットの作成・命名・削除・詳細・ポリシー・AWS managed バケット、system tables（スキーマ・クエリ）、タグ | table-buckets | [table-buckets](references/table-buckets/README.md) |
| S3 Tables のメンテナンス（compaction・snapshot 管理・未参照ファイル削除・record expiration）・ジョブ状態・名前空間・制限 | s3-tables-maintenance | [s3-tables-maintenance](references/s3-tables-maintenance/README.md) |
| テーブルの作成・削除・詳細・ポリシー・タグ、Glue テーブルからの移行（migration・型対応・レポート） | tables | [tables](references/tables/README.md) |
| テーブルへのアクセス: Glue Data Catalog 統合・Iceberg REST endpoint・クライアントカタログ、Athena / Redshift / EMR / Quick / Firehose / Glue ETL / SageMaker Unified Studio / MSK | accessing-tables | [accessing-tables](references/accessing-tables/README.md) |
| Iceberg V3、S3 Tables のレプリケーション、レプリケーションメトリクス、Aurora PostgreSQL からのレプリケーション、PutRows（設定・書き込み・JSON / Avro・監視）、Regions・quota、IPv6 | directly-ingest-data-into-s3-tables | [directly-ingest-data-into-s3-tables](references/directly-ingest-data-into-s3-tables/README.md) |
| S3 Tables の SSE-KMS、アクセス管理（ポリシー・AWS 管理ポリシー・SQL semantics・Lake Formation）、VPC エンドポイント、制限事項 | security-for-s3-tables | [security-for-s3-tables](references/security-for-s3-tables/README.md) |
| S3 Tables の CloudTrail・server access logging（Athena 集計）・CloudWatch メトリクス・EventBridge・Storage Lens for Tables（dashboard・権限・タグ・export） | logging-and-monitoring | [logging-and-monitoring](references/logging-and-monitoring/README.md) |
| 汎用バケットのログ・監視: CloudTrail（イベント・ログ例・有効化・リクエスト識別）、server access logging（有効化・ログ形式・保持・CloudWatch Logs 配信とクエリ・トラブルシューティング）、CloudWatch メトリクス（dimensions・metrics configuration・フィルター）、Event Notifications（種類・送信先、SQS / SNS / Lambda の設定・宛先権限・walkthrough・key name filtering・message structure）、EventBridge（有効化・event structure・mapping）、汎用バケットの S3 Storage Lens（metrics・glossary・権限・dashboard の作成 / 更新 / 無効化 / 削除 / 一覧 / 表示・タグ・helper files・metrics 閲覧・export 暗号化・export manifest / schema・CloudWatch publishing・Billing and Cost Management publishing・use cases（コスト / data protection / Object Ownership / パフォーマンス）・S3 Tables への export（naming / schema / permissions / query / AI assistants）・Organizations（trusted access・delegated admin）・Storage Lens groups（タグの追加 / 更新 / 削除 / 一覧・一覧 / 詳細表示 / 削除））、S3 Inventory（概要・設定・destination bucket policy・KMS・保存先と manifest・完了通知・Athena クエリ・Batch Operations 用の version ID の null 変換・Object ACL フィールド） | s3-logging-and-monitoring | [s3-logging-and-monitoring](references/s3-logging-and-monitoring/README.md) |
| 性能ガイドライン（503 監視・接続の水平スケール・byte-range fetch・retry・同一 Region・Transfer Acceleration・SDK）、設計パターン（キャッシュ・timeout / retry・並列化・高リクエストレートの prefix 分散） | optimizing-performance | [optimizing-performance](references/optimizing-performance/README.md) |
| 静的 website endpoint、website hosting の有効化、index / error document、公開アクセス権限、ログ、redirect（routing rules）、CORS（設定要素・設定・テスト・トラブルシューティング）、チュートリアル、CloudFront、クリーンアップ、Amplify Hosting | hosting-a-static-website | [hosting-a-static-website](references/hosting-a-static-website/README.md) |
| 汎用バケットのタグ（作成時のタグ・追加・表示・削除）、ABAC の有効化（`PutBucketAbac` / `GetBucketAbac`） | tagging-buckets | [tagging-buckets](references/tagging-buckets/README.md) |
| S3 Vectors のベクトルバケット・インデックス（作成・削除・ポリシー・タグ・index mode）、ベクトルの挿入・クエリ・削除、metadata filtering、全文 / hybrid 検索、quota、暗号化・PrivateLink・IAM ポリシー例・CloudTrail・server access logging（有効化・ログ形式・Athena）、OpenSearch / Bedrock KB / Glue 連携 | working-with-s3-vectors-and-vector | [working-with-s3-vectors-and-vector](references/working-with-s3-vectors-and-vector/README.md) |
| S3 Files の前提・入門、EC2 / Lambda / EKS / ECS へのマウント、クロスアカウント、file system・mount target・access point・ポリシー・タグ、同期、CloudWatch・CloudTrail、性能、暗号化・IAM・POSIX 権限、S3 Files Endpoints・ネットワーク経路、課金、ベストプラクティス、クォータ、トラブルシューティング | working-with-amazon-s3-files | [working-with-amazon-s3-files](references/working-with-amazon-s3-files/README.md) |
| IAM と S3、リクエスト認可の評価、API 操作の必要権限、バケットポリシー（追加・例・VPC endpoint・condition key）、identity-based policy、user policy の walkthrough、policy walkthrough（Example 1〜4）、AWS managed policies、Storage Lens の service-linked role、403 / IAM のトラブルシューティング、アクセスポイント（命名・alias・互換性・ポリシー・VPC・BPA・作成 / 一覧 / 詳細 / 削除・アクセスポイント経由のオブジェクト操作・タグ）、S3 Access Grants（インスタンス・ロケーション・grant・認証情報の発行・クロスアカウント・ディレクトリ ID・制限）、ACL（概要・設定・ポリシー例）、Block Public Access（アカウント / バケット設定）・public access の付与、IAM Access Analyzer for S3、bucket owner condition（expected bucket owner）、Object Ownership（ACL 無効化の前提・作成時 / 既存バケットへの設定・確認・新規バケットでの強制・トラブルシューティング） | access-control | [access-control](references/access-control/README.md) |
| S3 のセキュリティベストプラクティス、データ保護、デフォルト暗号化（設定・FAQ・CloudTrail 監視）、保存時の暗号化の更新（UpdateObjectEncryption）、SSE-S3、SSE-KMS（暗号化コンテキスト・クロスアカウント）、S3 Bucket Key（設定・確認・レプリケーション）、DSSE-KMS、SSE-C（ヘッダー・ブロック / 解除・既定の無効化 FAQ）、転送中の暗号化（TLS 1.2 / 1.3・`aws:SecureTransport`・`s3:TlsVersion`）、ハイブリッド post-quantum TLS（PQ-TLS）、インターネットワーク通信の保護、PrivateLink（インターフェイス VPC エンドポイント・private DNS・エンドポイントポリシー）、インフラストラクチャセキュリティ、コンプライアンス検証、レジリエンス、アクセス管理ツール一覧、データインベントリ | security | [security](references/security/README.md) |
| S3 Replication（汎用バケット）の live replication・CRR / SRR・双方向レプリケーション、複製対象・非対象、要件、レプリケーション設定 XML、IAM ロール・権限、同一 / 別アカウントの walkthrough、replica owner の変更、S3 RTC、SSE-KMS / DSSE-KMS / SSE-C オブジェクトの複製、メタデータ・delete marker の複製、一時停止・無効化、S3 Batch Replication（IAM・ジョブ作成）、トラブルシューティング、replication メトリクス・Storage Lens、replication 失敗イベント・失敗理由、replication status、Multi-Region Access Points（作成・命名・バケット選択・Block Public Access・詳細・削除・opt-in Region・PrivateLink・ARN とリクエスト・権限・制限・ルーティング・failover controls・レプリケーション・対応 API・監視とログ）、S3 Versioning（有効化・MFA delete・バージョンの追加 / 一覧 / 取得 / メタデータ / 復元 / 削除・delete marker・バージョン単位の ACL・versioning-suspended・トラブルシューティング）、S3 Object Lock（retention mode・legal hold・variable retention / event hold・考慮事項・設定）、AWS Backup | data-protection | [data-protection](references/data-protection/README.md) |
| コスト配分タグ、AWS Billing reports・usage report の読み方、エラー応答の課金、ストレージクラス（オブジェクト・バケット既定の設定）、Storage Class Analysis、S3 Intelligent-Tiering（アーカイブ階層・管理・復元）、Glacier ストレージクラスとアーカイブオブジェクトの復元（RestoreObject）、S3 Lifecycle（transition・expiration・設定・設定要素・フィルター・競合・設定例・トラブルシューティング・他のバケット設定との関係・イベント通知） | cost-optimization | [cost-optimization](references/cost-optimization/README.md) |
| REST API のリクエスト・common headers、IPv6 / dual-stack endpoint、SDK・IAM 認証情報での認証、redirect / routing、署名バージョン（SigV4 の Authorization header / chunked / trailer / query string / POST）、POST Object、request ID の取得、S3 Tables の object-level API、エラー応答とエラー処理のベストプラクティス、SigV2 の REST 認証 / POST（非推奨）、POST フォーム / POST policy（SigV4）・Amplify、POST Object restore、SelectObjectContent 応答、OPTIONS object、PUT / GET Bucket lifecycle（v1、非推奨） | s3-developer | [s3-developer](references/s3-developer/README.md) |
| S3 系 API の収録モデルの索引 | api | [api](references/api/README.md) |
| CreateJob / ListJobs（S3 Batch Operations）、PutPublicAccessBlock / PutBucketPolicy、Storage Lens・Object Lambda Access Point・S3 Access Grants・CreateAccessPoint / CreateMultiRegionAccessPoint、Outposts バケットの CreateBucket / GetBucket、データ型 | api (s3-control) | [s3-control](references/api/s3-control/README.md) |
| CreateMultipartUpload / UploadPart / CopyObject / DeleteObjects / RestoreObject、CreateBucket / CreateSession、GetObject / PutObject / ListObjectsV2 の入出力・エラー、データ型（`StorageClass` 等） | api (s3) | [s3](references/api/s3/README.md) |
| CreateFileSystem / CreateMountTarget / CreateAccessPoint / PutFileSystemPolicy（S3 Files）の入出力・エラー・型 | api (s3files) | [s3files](references/api/s3files/README.md) |
| CreateTableBucket / CreateNamespace / CreateTable / PutTableMaintenanceConfiguration / StartTableMigration（Iceberg テーブル）の入出力・エラー、データ型（`IcebergSchema`） | api (s3tables) | [s3tables](references/api/s3tables/README.md) |
| CreateVectorBucket / CreateIndex / PutVectors / QueryVectors / GetVectors（S3 Vectors）の入力・出力・エラー、データ型（`DistanceMetric` 等） | api (s3vectors) | [s3vectors](references/api/s3vectors/README.md) |
| S3 系 IAM アクションのアクセスレベル・リソース型・ARN・condition key、operation との対応 | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- R2 は `cloudflare-storage`、Cloud Storage は `gcp-storage`、Supabase Storage は `supabase`
- SDK は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- IAM 全般は `aws-iam`、AWS CLI 全般は `aws-cli`、Object Lambda の関数は `aws-lambda`、CloudFormation は `aws-cloudformation`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`s3-control` 2018-08-20・`s3` 2006-03-01・`s3files` 2025-05-05・`s3tables` 2018-05-10・`s3vectors` 2025-07-15）
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_s3*.html`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- 手書きガイド: Amazon S3 User Guide (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/`) の Markdown twin、取得 2026-12-02・2026-12-23・2026-12-24（ページごと）（CC BY-SA 4.0、コードは MIT-0）
- 手書きガイド: Amazon Simple Storage Service Developer Guide (`https://docs.aws.amazon.com/AmazonS3/latest/developerguide/`) の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `<model>/<version>/service-2.json`（版は上記と同じ）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `s3control` / `s3api` / `s3files` / `s3tables` / `s3vectors` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、`references/api/` ページの「IAM actions」行、手書きガイドの 22 カテゴリ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（`iam-actions/` の全ページと手書きガイドの 22 カテゴリ。`s3-object-lambda.md` のポリシー例はリソースベースのポリシー）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧の省略、Markdown 表への変換（Smithy モデルの変換を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。`references/iam-actions/` のポリシー例は、プレースホルダーを囲む `{{` `}}` を除去（対象のページには Adapted 行を記載）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
