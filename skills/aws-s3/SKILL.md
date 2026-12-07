---
name: aws-s3
description: >
  AWS (Amazon Web Services) の S3・S3 Control・S3 Files・S3 Tables・S3 Vectors API(s3-control) 型(NoSuchBucket・StorageClass・LifecycleRule)。GetObject・PutObject・ListObjectsV2・UploadPart・CreateFileSystem・CreateAccessGrant・CreateJob・PutPublicAccessBlock・CreateTable・PutVectors、IAM アクション(s3:/s3-object-lambda:/s3-outposts:/s3express:/s3files:/s3tables:/s3vectors:/sso:/iam:PassRole)、boto3・CLI 名(s3api/s3control)。
user-invocable: false
---

# aws-s3

AWS (Amazon Web Services) の Amazon S3 系スキル。S3 Control (`s3-control`)・S3 本体 (`s3`)・S3 Files (`s3files`)・S3 Tables (`s3tables`)・S3 Vectors (`s3vectors`) の各 API モデルの全 operation とデータ型、`s3:`・`s3-object-lambda:`・`s3express:`・`s3files:`・`s3tables:`・`s3vectors:` の IAM アクションを収録する。

- 収録済み: `s3-control` と `s3`（全 115 operation）の operation・データ型・エラー型（`operations-N.md`・`shapes-N.md`）
- 収録済み: `s3files`・`s3vectors` の各全 22 operation、`s3tables` の全 64 operation
- 収録済み（IAM）: `s3:` の IAM アクション 180 件（`s3-1.md`・`s3-2.md`）、`s3-object-lambda:`・`s3express:`・`s3files:`・`s3tables:`・`s3vectors:` のアクション・リソース型・condition key
- 収録済み（ガイド）: Amazon S3 User Guide の `overview` 20、`working-with-general-purpose-buckets` 25、`working-with-objects` 118、`working-with-directory-buckets` 75、`table-buckets` 16、`s3-tables-maintenance` 10、`tables` 16、`accessing-tables` 13 ページ
- 未収録: `s3-outposts:` の IAM ページ、S3 User Guide の残り

参照本文は英語（生成物と User Guide twin の転記）。

## ディレクトリ構成

```text
skills/aws-s3/
  SKILL.md
  LICENSE.md                 # ライセンス
  references/
    overview/                # 概要・入門（README + 20）
    working-with-general-purpose-buckets/  # 汎用バケット（README + 25）
    working-with-objects/    # オブジェクト操作（README + 118）
    working-with-directory-buckets/  # ディレクトリバケット（README + 75）
    table-buckets/           # table バケット（README + 16）
    s3-tables-maintenance/   # S3 Tables のメンテナンス・名前空間（README + 10）
    tables/                  # テーブル・移行・タグ（README + 16）
    accessing-tables/        # テーブルへのアクセス・統合（README + 13）
    api/                     # 機械生成: api-models-aws の Smithy モデル
      README.md
      s3-control/            # operations・shapes
      s3/                    # operations・shapes
      s3files/               # operations・shapes
      s3tables/              # operations・shapes
      s3vectors/             # operations・shapes
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md              # + サービス別ページ
```

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページを Read する

補足:
- operation の入出力・エラー → `references/api/<model>/README.md` から `operations-N.md` へ。型は `shapes-N.md`
- `s3-control` の `CreateBucket`・`GetBucket`・`DeleteBucket`・`PutBucketPolicy`・`PutBucketVersioning` は Outposts バケット用。汎用・ディレクトリバケットは `s3/operations-1.md`・`s3/operations-3.md`
- `s3files` の `CreateAccessPoint`・`GetAccessPoint`・`ListAccessPoints`・`TagResource` は S3 Control の同名 operation とは別物。`TagResource` は `s3tables`・`s3vectors` にもありモデルごとに別物
- `s3tables` の `*StorageLensConfiguration` は S3 Control の Storage Lens operation とは別物
- `Generated example (not in the official docs)` の要求行はモデル由来。`s3` と `s3tables/operations-1.md` の例は Smithy の `examples`
- `IAM actions` 行は Service Authorization Reference 由来（`not listed` は未記載）
- IAM のアクション・リソース ARN・condition key → `references/iam-actions/`。`s3:` のリソース型以降は `s3-2.md`

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| S3 の概要・入門、汎用 / ディレクトリ / table / vector バケット、S3 Files、アクセス制御、セキュリティ、コスト、監視、性能、静的サイト、タグ | overview | [references/overview/README.md](references/overview/README.md) |
| 汎用バケットの命名・名前空間・作成・一覧 / 空 / 削除、Mountpoint（mount-s3）、Storage Browser、Transfer Acceleration、Requester Pays | working-with-general-purpose-buckets | [references/working-with-general-purpose-buckets/README.md](references/working-with-general-purpose-buckets/README.md) |
| オブジェクトのキー・メタデータ・注釈・タグ、S3 Metadata tables、アップロード・マルチパート、条件付き読み書き / 削除、コピー・ダウンロード、チェックサム、キー一覧、presigned URL、S3 Object Lambda、Batch Operations（権限・ジョブ・Object Lock）、S3 Select | working-with-objects | [references/working-with-objects/README.md](references/working-with-objects/README.md) |
| ディレクトリバケット（S3 Express One Zone）の作成・命名・endpoint・Local Zones・ポリシー・削除・import・Lifecycle、オブジェクト操作（append / rename）、SSE-KMS・CreateSession、アクセスポイント、タグ、監視、性能 | working-with-directory-buckets | [references/working-with-directory-buckets/README.md](references/working-with-directory-buckets/README.md) |
| table バケットの作成・命名・削除・詳細・ポリシー・AWS managed バケット、system tables（スキーマ・クエリ）、タグ | table-buckets | [references/table-buckets/README.md](references/table-buckets/README.md) |
| S3 Tables のメンテナンス（compaction・snapshot 管理・未参照ファイル削除・record expiration・Intelligent-Tiering）・ジョブ状態・名前空間・制限 | s3-tables-maintenance | [references/s3-tables-maintenance/README.md](references/s3-tables-maintenance/README.md) |
| テーブルの作成・削除・詳細・ポリシー・タグ、Glue テーブルからの移行（migration・型対応・レポート） | tables | [references/tables/README.md](references/tables/README.md) |
| テーブルへのアクセス: Glue Data Catalog 統合・Iceberg REST endpoint・クライアントカタログ、Athena / Redshift / EMR / Quick / Firehose / Glue ETL / SageMaker Unified Studio / MSK | accessing-tables | [references/accessing-tables/README.md](references/accessing-tables/README.md) |
| S3 系 API の収録モデル（s3 / s3-control / s3files / s3tables / s3vectors）から目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| CreateJob / ListJobs（S3 Batch Operations）、PutPublicAccessBlock / PutBucketPolicy、Storage Lens・Object Lambda Access Point・CreateAccessGrant / GetDataAccess（S3 Access Grants）・CreateAccessPoint / CreateMultiRegionAccessPoint、Outposts バケットの CreateBucket / GetBucket、boto3 名・AWS CLI 名・IAM アクション、データ型 | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| CreateMultipartUpload / UploadPart / CopyObject / DeleteObjects / RestoreObject、CreateBucket / PutBucketCors / CreateSession、GetObject / HeadObject / PutObject / ListObjectsV2 の入出力・エラー、boto3 名・AWS CLI（`aws s3api`）・IAM アクション、データ型（`StorageClass` 等） | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CreateFileSystem / CreateMountTarget / CreateAccessPoint / PutFileSystemPolicy（S3 Files）の入出力・エラー・型 | api (s3files) | [references/api/s3files/README.md](references/api/s3files/README.md) |
| CreateTableBucket / CreateNamespace / CreateTable / PutTableMaintenanceConfiguration / StartTableMigration（Iceberg テーブル）の入出力・エラー、データ型（`IcebergSchema`） | api (s3tables) | [references/api/s3tables/README.md](references/api/s3tables/README.md) |
| CreateVectorBucket / CreateIndex / PutVectors / QueryVectors / GetVectors（S3 Vectors）の入力・出力・エラー、データ型（`DistanceMetric` 等） | api (s3vectors) | [references/api/s3vectors/README.md](references/api/s3vectors/README.md) |
| ポリシーに書く S3 系 IAM アクションのアクセスレベル・リソース型・ARN・condition key、operation との対応を引く | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- R2 は `cloudflare-storage`、Cloud Storage は `gcp-storage`、Supabase Storage は `supabase`
- IAM 全般は `aws-iam`、AWS CLI 全般は `aws-cli`、Object Lambda の関数は `aws-lambda`、CloudFormation は `aws-cloudformation`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`s3-control` 2018-08-20・`s3` 2006-03-01・`s3files` 2025-05-05・`s3tables` 2018-05-10・`s3vectors` 2025-07-15）
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_s3*.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- 手書きガイド: Amazon S3 User Guide (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/`) の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<model>/<version>/service-2.json`（版は上記と同じ）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `s3control` / `s3api` / `s3files` / `s3tables` / `s3vectors` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、`references/api/` ページの「IAM actions」行、手書きガイドの 8 カテゴリ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（`iam-actions/` の `s3-1.md`・`s3-2.md`・`s3express.md` と手書きガイドの 8 カテゴリ）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧の省略、Markdown 表への変換（Smithy モデルの変換を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
