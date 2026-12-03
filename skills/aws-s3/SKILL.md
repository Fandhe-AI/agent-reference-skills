---
name: aws-s3
description: >
  AWS (Amazon Web Services) の Amazon S3・S3 Control API (s3/s3-control) operation・型 (NoSuchBucket・StorageClass・LifecycleRule)。GetObject・PutObject・HeadObject・ListObjectsV2・CreateAccessGrant・CreateJob・GetDataAccess・ListJobs・PutPublicAccessBlock・PutStorageLensConfiguration・TagResource・UpdateJobStatus、IAM アクション (s3:/s3-outposts:/s3express:/sso:/iam:PassRole)、boto3 メソッド名・AWS CLI 名 (s3api/s3control)。
user-invocable: false
---

# aws-s3

AWS (Amazon Web Services) の Amazon S3 系スキル。S3 Control API (`s3-control` モデル) の全 operation とデータ型、S3 API 本体 (`s3` モデル) のデータ型と operation の一部を収録する。

- 収録済み: S3 Control の API operation 表（97 operation。`operations-1.md` = `AssociateAccessGrantsIdentityCenter` 〜 `ListAccessPointsForDirectoryBuckets`、`operations-2.md` = `ListAccessPointsForObjectLambda` 〜 `Update*`）、データ型・エラー型（`shapes-1.md`・`shapes-2.md`、Smithy モデル由来）、各 operation の IAM アクション・boto3 メソッド名・AWS CLI コマンド名
- 収録済み（S3 API 本体のデータ型）: `s3` モデルのデータ型・エラー型（`api/s3/shapes-1.md`・`shapes-2.md`。`NoSuchBucket`・`StorageClass`・`LifecycleRule` 等）
- 収録済み（一部）: `s3` の operation 表 99 operation（`api/s3/operations-1.md` = `AbortMultipartUpload` 〜 `GetBucketDefaultStorageClass`、`operations-2.md` = `GetBucketEncryption` 〜 `ListDirectoryBuckets`、`operations-3.md` = `ListMultipartUploads` 〜 `PutObjectAcl`。part 4 は未収録）
- 未収録（今後追加）: `s3` モデルの残りの operation（`operations-4`）、`s3:` プレフィックスの IAM アクション・リソース型・condition key、S3 のガイド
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
        README.md                 # operation 一覧とデータ型
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名（part 1/2）
        operations-2.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名（part 2/2）
        shapes-1.md               # データ型・エラー型（part 1/2）
        shapes-2.md               # データ型・エラー型（part 2/2）
      s3/
        README.md                 # s3 の operation とデータ型の索引
        operations-1.md           # operation の入力・出力・エラー・IAM アクション・boto3 / CLI 名（part 1/4）
        operations-2.md           # 同上（part 2/4）
        operations-3.md           # 同上（part 3/4）
        shapes-1.md               # S3 API 本体のデータ型・エラー型（part 1/2）
        shapes-2.md               # S3 API 本体のデータ型・エラー型（part 2/2）
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- operation の入力・出力・エラー → `references/api/s3-control/README.md` から `operations-1.md` / `operations-2.md` のアンカーへ（`s3` の operation は `s3/README.md` から `operations-1.md`〜`operations-3.md` のアンカーへ。part 1〜3 を収録）。型の定義は各モデルの `shapes-1.md` / `shapes-2.md`（`s3` は `NoSuchBucket`・`BucketAlreadyExists`・`StorageClass`・`LifecycleRule` 等）
- `s3-control/README.md` は S3 Control の全 operation の索引。`CreateBucket`・`GetBucket`・`DeleteBucket`・`PutBucketPolicy`・`PutBucketVersioning` は Outposts バケットの operation で、汎用・ディレクトリバケットの `CreateBucket`・`DeleteBucket` は `s3/operations-1.md`、`PutBucketPolicy`・`PutBucketVersioning` は `s3/operations-3.md`
- s3-control のページ内の `Generated example (not in the official docs)` の要求行は、モデルの protocol（`restXml`）と HTTP バインディング（`smithy.api#http`）から組み立てたもので、値と本文を含まない。`s3` のページの例は `Example from the model (smithy.api#examples ...) verbatim` 形式で、要求行の生成は無い
- `IAM actions` 行は Service Authorization Reference の対応表由来。`not listed` はこの operation に対応するアクションを確かめられる形で記載していないことを示す（理由は各ページの Notes）。`s3-object-lambda:`・`s3-outposts:`・`s3express:`、Access Grants 系の `sso:` / `identitystore:` もあり、1 つの operation に複数のアクションが対応しうる。operation 自身の API Reference ページへリンクするアクション（`s3express:TagResource` 等）は併記し、Notes に「Added from the actions table」と根拠を書く。`Also named in the description` 行は、説明文が名指しするが対応表に無い権限（`iam:PassRole`・`kms:Decrypt`・`s3express:CreateSession` 等）を示す
- `s3:` プレフィックスのアクション単位の説明・リソース型・condition key は未収録（今後追加）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| S3 Control API の収録 operation から目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| ListJobs / UpdateJobStatus / CreateJob / DescribeJob（S3 Batch Operations）の入力・出力・エラーを知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| PutPublicAccessBlock / GetPublicAccessBlock / PutBucketPolicy / PutBucketReplication / PutBucketLifecycleConfiguration の入力・出力・エラーを知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| Storage Lens・Object Lambda Access Point・CreateAccessGrant / GetDataAccess / ListAccessGrants（S3 Access Grants）の operation を知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| CreateAccessPoint / GetAccessPoint / CreateMultiRegionAccessPoint / GetMultiRegionAccessPointRoutes、Outposts バケットの CreateBucket / GetBucket の入力・出力・エラーを知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| operation の boto3 メソッド名（client `s3control`）・AWS CLI コマンド名・IAM アクション（`s3:` / `s3-outposts:` / `s3express:`）を知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| S3 Control のデータ型（構造体・列挙型・エラー型）を知りたい | api (s3-control) | [references/api/s3-control/README.md](references/api/s3-control/README.md) |
| CreateMultipartUpload / CompleteMultipartUpload / AbortMultipartUpload（マルチパートアップロード）の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CopyObject / DeleteObject / DeleteObjects / DeleteObjectTagging の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CreateBucket / DeleteBucket / DeleteBucketPolicy / GetBucketAcl / GetBucketCors（汎用・ディレクトリバケット）の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| CreateSession（ディレクトリバケットのセッション認証）の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| GetObject / HeadObject / ListBuckets / ListDirectoryBuckets / GetBucketEncryption / GetBucketVersioning の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| PutObject / PutObjectAcl / ListObjectsV2 / ListObjectVersions / ListParts の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| PutBucketPolicy / PutBucketLifecycleConfiguration / PutBucketVersioning / PutBucketCors（汎用・ディレクトリバケット）の入力・出力・エラーを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| `s3` operation の boto3 メソッド名（client `s3`）・AWS CLI コマンド名（`aws s3api`）・IAM アクションを知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |
| S3 のデータ型（`StorageClass`・`LifecycleRule`・`ReplicationRule`・`Tagging`・`NoSuchBucket` 等のエラー型）を知りたい | api (s3) | [references/api/s3/README.md](references/api/s3/README.md) |

`samples/` と `scripts/` は本スキルに無い。

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。S3 Control は `models/s3-control/service/2018-08-20/s3-control-2018-08-20.json`、S3 API 本体は `models/s3/service/2006-03-01/s3-2006-03-01.json`
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`、`list_s3.html`・`list_s3-object-lambda.html`・`list_s3outposts.html`・`list_s3express.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `s3control/2018-08-20/service-2.json`・`s3/2006-03-01/service-2.json` から、botocore の `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `s3control` / `s3api` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例）は MIT-0（現在の収録ページにポリシー例は無い）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、短縮、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。安全性・正しさのために変えたコードは直前に `Adapted (not in the official docs): ...` の行を置く。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
