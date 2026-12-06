---
name: aws-s3
description: >
  AWS (Amazon Web Services) の S3・S3 Control・S3 Files・S3 Tables・S3 Vectors API(s3-control) 型(NoSuchBucket・StorageClass・LifecycleRule)。GetObject・PutObject・ListObjectsV2・UploadPart・CreateFileSystem・CreateAccessGrant・CreateJob・PutPublicAccessBlock・CreateTable・PutVectors、IAM アクション(s3:/s3-object-lambda:/s3-outposts:/s3express:/s3files:/s3tables:/s3vectors:/sso:/iam:PassRole)、boto3・CLI 名(s3api/s3control)。
user-invocable: false
---

# aws-s3

AWS (Amazon Web Services) の Amazon S3 系スキル。S3 Control API (`s3-control` モデル) と S3 API 本体 (`s3` モデル)、S3 Files API (`s3files` モデル)、S3 Tables API (`s3tables` モデル)、S3 Vectors API (`s3vectors` モデル) の全 operation とデータ型、`s3:`・`s3-object-lambda:`・`s3express:`・`s3files:`・`s3tables:`・`s3vectors:` の IAM アクションを収録する。

- 収録済み: `s3-control` と `s3`（全 115 operation）の operation・データ型・エラー型（`operations-N.md`・`shapes-N.md`）
- 収録済み: `s3files`・`s3vectors` の各全 22 operation、`s3tables` の全 64 operation と各データ型
- 収録済み（IAM）: `s3:` の IAM アクション 180 件（`s3-1.md`・`s3-2.md`）、`s3-object-lambda:`・`s3express:`・`s3files:`・`s3tables:`・`s3vectors:` のアクション・リソース型・condition key
- 収録済み（ガイド）: Amazon S3 User Guide の `overview` 20 ページ、`working-with-general-purpose-buckets` 25 ページ、`working-with-objects` 118 ページ（キー・メタデータ・アップロード・presigned URL・Object Lambda・Batch Operations・S3 Select）、`working-with-directory-buckets` 25 ページ（S3 Express One Zone・Local Zones・エンドポイント・import・Lifecycle）
- 未収録: `s3-outposts:` の IAM ページ、S3 User Guide の残り

参照本文は英語（Smithy モデル・Service Authorization Reference の生成物と User Guide twin の転記）。

## ディレクトリ構成

```text
skills/aws-s3/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示
  references/
    overview/                     # 手書きガイド: 概要・入門（README + 20）
    working-with-general-purpose-buckets/  # 手書きガイド: 汎用バケット（README + 25）
    working-with-objects/         # 手書きガイド: オブジェクト操作（README + 118）
    working-with-directory-buckets/  # 手書きガイド: ディレクトリバケット（README + 25）
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      s3-control/                 # README + operations-1〜2・shapes-1〜2
      s3/                         # README + operations-1〜4・shapes-1〜2
      s3files/                    # README + operations-1・shapes-1
      s3tables/                   # README + operations-1〜2・shapes-1
      s3vectors/                  # README + operations-1・shapes-1
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md                   # + s3-1・s3-2・s3-object-lambda・s3express・s3files・s3tables・s3vectors
```

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページを Read する

補足:
- operation の入力・出力・エラー → `references/api/<model>/README.md` から各 `operations-N.md` のアンカーへ。型は各モデルの `shapes-N.md`
- `s3-control` の `CreateBucket`・`GetBucket`・`DeleteBucket`・`PutBucketPolicy`・`PutBucketVersioning` は Outposts バケット用。汎用・ディレクトリバケットは `s3/operations-1.md`（`CreateBucket`・`DeleteBucket`）・`s3/operations-3.md`（`PutBucketPolicy`・`PutBucketVersioning`）
- `s3files` の `CreateAccessPoint`・`GetAccessPoint`・`ListAccessPoints`・`TagResource` は S3 Control の同名 operation とは別物。`TagResource` は `s3tables`・`s3vectors` にもあり、モデルごとに別物
- `s3tables` の `*StorageLensConfiguration` は、S3 Control の Storage Lens operation とは別物
- `Generated example (not in the official docs)` の要求行はモデルから組み立てたもの。`s3` と `s3tables/operations-1.md` の例は Smithy の `examples` 由来
- `IAM actions` 行は Service Authorization Reference の対応表由来（`not listed` は未記載の印）
- IAM ポリシーのアクション・リソース ARN・condition key → `references/iam-actions/`。`s3:` のリソース型以降は `s3-2.md`

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| S3 の概要・入門（console / CLI）、汎用 / ディレクトリ / table / vector バケット、S3 Files、アクセス制御、セキュリティ、コスト、監視、性能、静的サイト、タグ付け、クォータ | overview | [references/overview/README.md](references/overview/README.md) |
| 汎用バケットの命名規則・名前空間・作成・一覧 / 空 / 削除、Mountpoint（mount-s3）、Storage Browser、Transfer Acceleration、Requester Pays | working-with-general-purpose-buckets | [references/working-with-general-purpose-buckets/README.md](references/working-with-general-purpose-buckets/README.md) |
| オブジェクトのキー命名・メタデータ・注釈（annotations）・オブジェクトタグ、S3 Metadata tables、アップロード・マルチパートアップロード、条件付き読み取り / 書き込み / 削除、コピー・ダウンロード・削除、チェックサム、キー一覧、フォルダー / プロパティ（console）、presigned URL、S3 Object Lambda、Batch Operations（権限・ジョブ・Object Lock・障害対応）、S3 Select（SQL リファレンス） | working-with-objects | [references/working-with-objects/README.md](references/working-with-objects/README.md) |
| ディレクトリバケット（S3 Express One Zone）の作成・命名規則・Regional / Zonal endpoint・VPC endpoint・Local Zones・バケットポリシー・空 / 削除・一覧・import・Lifecycle | working-with-directory-buckets | [references/working-with-directory-buckets/README.md](references/working-with-directory-buckets/README.md) |
| S3 系 API の収録モデル（s3 / s3-control / s3files / s3tables / s3vectors）から目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| ListJobs / UpdateJobStatus / CreateJob / DescribeJob（S3 Batch Operations）、PutPublicAccessBlock / GetPublicAccessBlock / PutBucketPolicy、Storage Lens・Object Lambda Access Point・CreateAccessGrant / GetDataAccess（S3 Access Grants）・CreateAccessPoint / CreateMultiRegionAccessPoint、Outposts バケットの CreateBucket / GetBucket、boto3 名・AWS CLI 名・IAM アクション、データ型 | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| CreateMultipartUpload / UploadPart / CopyObject / DeleteObjects / PutObjectTagging / RestoreObject、CreateBucket / PutBucketPolicy / PutBucketCors / CreateSession、GetObject / HeadObject / ListBuckets / PutObject / ListObjectsV2 の入力・出力・エラー、boto3 メソッド名・AWS CLI コマンド名（`aws s3api`）・IAM アクション、データ型（`StorageClass`・`LifecycleRule`・`NoSuchBucket` 等）を知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CreateFileSystem / CreateMountTarget / CreateAccessPoint / PutFileSystemPolicy（S3 Files）の入力・出力・エラー、データ型 | api (s3files) | [references/api/s3files/README.md](references/api/s3files/README.md) |
| CreateTableBucket / CreateNamespace / CreateTable / UpdateTableMetadataLocation / PutTableMaintenanceConfiguration / PutRows（Iceberg テーブル・マイグレーション）の入力・出力・エラー、データ型（`IcebergSchema` 等） | api (s3tables) | [references/api/s3tables/README.md](references/api/s3tables/README.md) |
| CreateVectorBucket / CreateIndex / PutVectors / QueryVectors / GetVectors（S3 Vectors）の入力・出力・エラー、データ型（`DistanceMetric` 等） | api (s3vectors) | [references/api/s3vectors/README.md](references/api/s3vectors/README.md) |
| ポリシーに書く S3 系 IAM アクションのアクセスレベル・リソース型・ARN・condition key、operation との対応（`s3`・`s3files`・`s3tables`）を引く | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- R2 は `cloudflare-storage`、Cloud Storage は `gcp-storage`、Supabase Storage は `supabase`
- IAM 全般は `aws-iam`、AWS CLI 全般は `aws-cli`、Object Lambda の関数は `aws-lambda`、CloudFormation は `aws-cloudformation`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`s3-control` 2018-08-20・`s3` 2006-03-01・`s3files` 2025-05-05・`s3tables` 2018-05-10・`s3vectors` 2025-07-15）
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_s3*.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- 手書きガイド: Amazon S3 User Guide (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/`) の Markdown twin、取得 2026-12-02（CC BY-SA 4.0、コードは MIT-0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `<model>/<version>/service-2.json`（`s3control`・`s3`・`s3files`・`s3tables`・`s3vectors`、版は上記と同じ）から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `s3control` / `s3api` / `s3files` / `s3tables` / `s3vectors` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/`、`references/api/` ページの「IAM actions」行、手書きガイドの `references/overview/`・`references/working-with-general-purpose-buckets/`・`references/working-with-objects/`・`references/working-with-directory-buckets/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0（`iam-actions/` の `s3-1.md`・`s3-2.md`・`s3express.md` と手書きガイドの 4 カテゴリ）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、callout の GitHub alert 化、画像・リンク一覧の省略、Markdown 表への変換（Smithy モデルの変換を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
