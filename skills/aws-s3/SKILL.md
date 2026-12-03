---
name: aws-s3
description: >
  AWS (Amazon Web Services) の Amazon S3・S3 Control・S3 Files・S3 Tables API(s3/s3-control/s3files/s3tables) operation・型(NoSuchBucket・StorageClass・LifecycleRule)。GetObject・PutObject・ListObjectsV2・UploadPart・CreateFileSystem・CreateAccessGrant・CreateJob・PutPublicAccessBlock・TagResource・UpdateJobStatus、IAM アクション(s3:/s3-outposts:/s3express:/s3files:/sso:/iam:PassRole)、boto3・AWS CLI 名(s3api/s3control)。
user-invocable: false
---

# aws-s3

AWS (Amazon Web Services) の Amazon S3 系スキル。S3 Control API (`s3-control` モデル) と S3 API 本体 (`s3` モデル)、S3 Files API (`s3files` モデル) の全 operation とデータ型、S3 Tables API (`s3tables` モデル) のデータ型を収録する。

- 収録済み: S3 Control の API operation 表（97 operation。`operations-1.md` = `AssociateAccessGrantsIdentityCenter` 〜 `ListAccessPointsForDirectoryBuckets`、`operations-2.md` = `ListAccessPointsForObjectLambda` 〜 `Update*`）、データ型・エラー型（`shapes-1.md`・`shapes-2.md`）、各 operation の IAM アクション・boto3 メソッド名・AWS CLI コマンド名
- 収録済み: `s3` の全 115 operation（`api/s3/operations-1.md`〜`operations-4.md`）とデータ型・エラー型（`shapes-1.md`・`shapes-2.md`。`NoSuchBucket`・`StorageClass`・`LifecycleRule` 等）
- 収録済み: `s3files` の全 22 operation（`api/s3files/operations-1.md`）とデータ型（`shapes-1.md`）
- 収録済み（データ型のみ）: `s3tables` のデータ型（`api/s3tables/shapes-1.md`。operation は未収録）
- 未収録（今後追加）: `s3tables` の operation、`s3:` プレフィックスの IAM アクション・リソース型・condition key、S3 のガイド
- `aws-services-index`（AWS サービス名 → 担当スキルの逆引き）を別スキルとして追加予定

参照本文は英語（Smithy モデルおよび Service Authorization Reference からの生成物）。

## ディレクトリ構成

```text
skills/aws-s3/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      s3-control/
        README.md                 # operation 一覧
        operations-1.md           # operation ページ（part 1/2）
        operations-2.md           # 同上（part 2/2）
        shapes-1.md               # データ型（part 1/2）
        shapes-2.md               # 同上（part 2/2）
      s3/
        README.md                 # 索引
        operations-1.md           # operation ページ（part 1/4）
        operations-2.md           # 同上（part 2/4）
        operations-3.md           # 同上（part 3/4）
        operations-4.md           # 同上（part 4/4）
        shapes-1.md               # データ型（part 1/2）
        shapes-2.md               # 同上（part 2/2）
      s3files/
        README.md                 # 索引
        operations-1.md           # operation ページ
        shapes-1.md               # データ型・エラー型
      s3tables/
        README.md                 # 索引
        shapes-1.md               # データ型・エラー型
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/<model>/README.md` から各 `operations-N.md` のアンカーへ。型の定義は各モデルの `shapes-N.md`（`s3` は `NoSuchBucket`・`BucketAlreadyExists`・`StorageClass`・`LifecycleRule` 等）
- `s3-control/README.md` は S3 Control の全 operation の索引。`CreateBucket`・`GetBucket`・`DeleteBucket`・`PutBucketPolicy`・`PutBucketVersioning` は Outposts バケットの operation で、汎用・ディレクトリバケットの `CreateBucket`・`DeleteBucket` は `s3/operations-1.md`、`PutBucketPolicy`・`PutBucketVersioning` は `s3/operations-3.md`
- `s3files` の `CreateAccessPoint`・`GetAccessPoint`・`ListAccessPoints`・`TagResource` は S3 Files（IAM プレフィックス `s3files:`）の operation で、S3 Control の同名 operation とは別物
- `Generated example (not in the official docs)` の要求行は、モデルの protocol と HTTP バインディング（`smithy.api#http`）から組み立てたもので、値と本文を含まない。`s3-control`（`restXml`）と `s3files`（`restJson1`）のページにある。`s3` のページの例は `Example from the model (smithy.api#examples ...) verbatim` 形式
- `IAM actions` 行は Service Authorization Reference の対応表由来。`not listed` はこの operation に対応するアクションを確かめられる形で記載していないことを示す（理由は各ページの Notes）。`s3-object-lambda:`・`s3-outposts:`・`s3express:`・`s3files:`、Access Grants 系の `sso:` / `identitystore:` もあり、1 つの operation に複数のアクションが対応しうる（`s3express:TagResource` 等の併記は Notes に根拠あり）。`Also named in the description` 行は、説明文が名指しするが対応表に無い権限（`iam:PassRole`・`kms:Decrypt`・`s3express:CreateSession` 等）を示す

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| S3 系 API の収録モデル（s3 / s3-control / s3files / s3tables）から目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| ListJobs / UpdateJobStatus / CreateJob / DescribeJob（S3 Batch Operations）、PutPublicAccessBlock / GetPublicAccessBlock / PutBucketPolicy / PutBucketReplication / PutBucketLifecycleConfiguration の入力・出力・エラーを知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| Storage Lens・Object Lambda Access Point・CreateAccessGrant / GetDataAccess / ListAccessGrants（S3 Access Grants）、CreateAccessPoint / GetAccessPoint / CreateMultiRegionAccessPoint / GetMultiRegionAccessPointRoutes、Outposts バケットの CreateBucket / GetBucket の operation を知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| operation の boto3 メソッド名（client `s3control`）・AWS CLI コマンド名・IAM アクション（`s3:` / `s3-outposts:` / `s3express:`）、S3 Control のデータ型（構造体・列挙型・エラー型）を知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| CreateMultipartUpload / CompleteMultipartUpload / AbortMultipartUpload / UploadPart / UploadPartCopy（マルチパートアップロード）の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CopyObject / DeleteObject / DeleteObjects / DeleteObjectTagging / PutObjectTagging / RenameObject の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| PutObjectRetention / PutObjectLegalHold / RestoreObject / SelectObjectContent / WriteGetObjectResponse の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CreateBucket / DeleteBucket / DeleteBucketPolicy / GetBucketAcl / GetBucketCors / PutBucketPolicy / PutBucketLifecycleConfiguration / PutBucketVersioning / PutBucketCors（汎用・ディレクトリバケット）、CreateSession（ディレクトリバケットのセッション認証）の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| GetObject / HeadObject / ListBuckets / ListDirectoryBuckets / GetBucketEncryption / GetBucketVersioning / PutObject / PutObjectAcl / ListObjectsV2 / ListObjectVersions / ListParts の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| `s3` operation の boto3 メソッド名（client `s3`）・AWS CLI コマンド名（`aws s3api`）・IAM アクション、データ型（`StorageClass`・`LifecycleRule`・`ReplicationRule`・`Tagging`・`NoSuchBucket` 等のエラー型）を知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CreateFileSystem / CreateMountTarget / CreateAccessPoint / PutSynchronizationConfiguration / PutFileSystemPolicy（S3 Files）の入力・出力・エラー、データ型を知りたい | api (s3files) | [references/api/s3files/README.md](references/api/s3files/README.md) |
| S3 Tables のデータ型（`IcebergSchema`・`MigrationState` 等。operation は未収録）を知りたい | api (s3tables) | [references/api/s3tables/README.md](references/api/s3tables/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。S3 Control は `models/s3-control/service/2018-08-20/s3-control-2018-08-20.json`、S3 API 本体は `models/s3/service/2006-03-01/s3-2006-03-01.json`、S3 Files は `models/s3files/service/2025-05-05/s3files-2025-05-05.json`、S3 Tables は `models/s3tables/service/2018-05-10/s3tables-2018-05-10.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_s3.html`・`list_s3-object-lambda.html`・`list_s3outposts.html`・`list_s3express.html`・`list_s3files.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `s3control/2018-08-20/service-2.json`・`s3/2006-03-01/service-2.json`・`s3files/2025-05-05/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `s3control` / `s3api` / `s3files` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0（現在の収録ページにポリシー例は無い）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
