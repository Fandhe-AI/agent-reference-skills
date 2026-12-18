---
name: aws-storage-other
description: >
  AWS (Amazon Web Services) の Backup・DataSync・DRS・EFS・FSx・Snowball・Storage Gateway・Transfer Family（backup-external・backup-gateway・backupsearch・drs・efs・fsx・snowball・storage-gateway・transfer）の operation・型。CreateBackupPlan・StartBackupJob・StartSearchJob・CreateTask・StartRecovery・StartReplication・CreateFileSystem・CreateJob・ActivateGateway・TestIdentityProvider、BackupPlan・BackupJob・Lifecycle、IAM・boto3・CLI名
user-invocable: false
---

# aws-storage-other

AWS (Amazon Web Services) のその他のストレージ系スキル（Backup 系・DataSync・DRS・EFS・FSx・Glacier・Snow 系・Storage Gateway・Transfer）。現在は部分収録。

- 収録済み（全 operation・データ型・エラー型。各 operation の入出力は `operations-N.md`、型は `shapes-N.md`）:
  - `backup`（`operations-1.md`〜`operations-3.md`・`shapes-1.md`・`shapes-2.md`）
  - `backup-external`・`backup-gateway`・`backupsearch`・`efs`・`glacier`・`snow-device-management`・`snowball`: 各 `operations-1.md`・`shapes-1.md`
  - `datasync`・`drs`: `operations-1.md`・`operations-2.md`・`shapes-1.md`。`drs` の `LaunchConfiguration`・`ReplicationConfiguration` などの応答型は各 operation の Response に展開済み
  - `fsx`: `operations-1.md`・`operations-2.md`・`shapes-1.md`〜`shapes-3.md`。`storage-gateway`: `operations-1.md`〜`operations-3.md`・`shapes-1.md`
- 一部収録: `transfer` は `operations-2.md`（`TestIdentityProvider`・`UntagResource`・`Update*`）・`shapes-1.md`・`shapes-2.md` のみ。`operations-1.md` の operation（`Create*`・`Delete*`・`Describe*`・`List*`・`Start*` 等）は未収録で README にも行が無い
- `IAM actions` 行は Service Authorization Reference 由来。`backup-external` は全行 "not listed"、`efs` の `CreateMountSession` も同様。プレフィックスは `glacier:`・`snowball:`・`storagegateway:`・`backup-search:`（`backupsearch`）・`elasticfilesystem:`（`efs`）・`transfer:` など
- 未収録: `transfer` の `operations-1.md`・IAM アクションのページ（`references/iam-actions/`）・手書きガイド

参照本文は英語（Smithy モデル等からの生成物）。`samples/` と `scripts/` は無い。

## ディレクトリ構成

```text
skills/aws-storage-other/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      backup/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
        shapes-2.md
      backupsearch/
        README.md
        operations-1.md
        shapes-1.md
      backup-external/
        README.md
        operations-1.md
        shapes-1.md
      backup-gateway/
        README.md
        operations-1.md
        shapes-1.md
      datasync/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      drs/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      efs/
        README.md
        operations-1.md
        shapes-1.md
      fsx/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
        shapes-3.md
      glacier/
        README.md
        operations-1.md
        shapes-1.md
      snow-device-management/
        README.md
        operations-1.md
        shapes-1.md
      snowball/
        README.md
        operations-1.md
        shapes-1.md
      storage-gateway/
        README.md
        operations-1.md
        operations-2.md
        operations-3.md
        shapes-1.md
      transfer/
        README.md
        operations-2.md
        shapes-1.md
        shapes-2.md
```

## 探索手順

1. 下記マッピング表でモデルの README（例: `references/api/backup-gateway/README.md`）を探し、operation またはデータ型のページを特定する
2. 該当ページを Read する

補足:
- operation は `operations-N.md` の `### <Operation>` 見出し（例: `CreateGateway`）で引ける（複数ページに分かれるモデルは README の表から引く）。データ型・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける（`backup` は `shapes-1.md`・`shapes-2.md`、`fsx` は `shapes-1.md`〜`shapes-3.md` に分割）
- `fsx`・`glacier`・`snow-device-management`・`snowball`・`storage-gateway`・`transfer` のデータ型は README に型名の表が無い（operation の表のみ）ため、各 `shapes-*.md` の `### <型名>` 見出しを grep で引く
- `glacier`（ボールト型の Amazon Glacier API）は新規の顧客を受け付けていない。`NoLongerSupportedException` の説明と Developer Guide の記述を `Availability` 行などに引用している。`storage-gateway` の `Availability` 行は、モデルの service の説明文（FSx File Gateway の新規受付終了）の引用
- `efs` の `CreateTags`・`DeleteTags`・`DescribeTags` は Notes に Deprecated とある。`transfer` の operation は `operations-2.md` の分だけ README に載る。型は `shapes-1.md`・`shapes-2.md` を grep

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|---|---|---|
| 収録モデルの索引 | api | [api](references/api/README.md) |
| AWS Backup の operation（CreateBackupPlan・StartBackupJob・CreateLegalHold 等）の入出力・エラー、データ型 | api (backup) | [backup](references/api/backup/README.md) |
| AWS Backup Search の operation（StartSearchJob・StartSearchResultExportJob 等）の入出力・エラー、データ型 | api (backupsearch) | [backupsearch](references/api/backupsearch/README.md) |
| AWS Backup External の operation（CreateAppliance・CreateResourceProvider 等）の入出力・エラー、データ型 | api (backup-external) | [backup-external](references/api/backup-external/README.md) |
| AWS Backup Gateway の operation（CreateGateway・ImportHypervisorConfiguration 等）の入出力・エラー、データ型 | api (backup-gateway) | [backup-gateway](references/api/backup-gateway/README.md) |
| AWS DataSync の operation（CreateTask・StartTaskExecution・CreateLocationS3 等）の入出力・エラー、データ型 | api (datasync) | [datasync](references/api/datasync/README.md) |
| AWS Elastic Disaster Recovery の operation（StartRecovery・StartReplication・CreateRecoveryPlan 等）の入出力・エラー、データ型 | api (drs) | [drs](references/api/drs/README.md) |
| Amazon EFS の operation（CreateFileSystem・CreateMountTarget・CreateAccessPoint 等）の入出力・エラー、データ型 | api (efs) | [efs](references/api/efs/README.md) |
| Amazon FSx の operation（CreateFileSystem・CreateVolume・CreateDataRepositoryTask 等）の入出力・エラー、データ型 | api (fsx) | [fsx](references/api/fsx/README.md) |
| Amazon Glacier の operation（CreateVault・InitiateJob・UploadArchive 等）の入出力・エラー、データ型 | api (glacier) | [glacier](references/api/glacier/README.md) |
| AWS Snow Device Management の operation（CreateTask・DescribeDevice・ListDevices 等）の入出力・エラー、データ型 | api (snow-device-management) | [snow-device-management](references/api/snow-device-management/README.md) |
| Amazon Import/Export Snowball の operation（CreateJob・CreateCluster・DescribeJob 等）の入出力・エラー、データ型 | api (snowball) | [snowball](references/api/snowball/README.md) |
| AWS Storage Gateway の operation（ActivateGateway・CreateNFSFileShare・UpdateGatewayInformation 等）の入出力・エラー、データ型 | api (storage-gateway) | [storage-gateway](references/api/storage-gateway/README.md) |
| AWS Transfer Family の operation（UpdateServer・UpdateUser・TestIdentityProvider 等）の入出力・エラー、データ型 | api (transfer) | [transfer](references/api/transfer/README.md) |

## 他スキルとの使い分け

- S3 は `aws-s3`、IAM ポリシー・STS は `aws-iam`、EBS ボリューム・スナップショットは `aws-ec2-compute`（`ebs` / `ec2` モデル）
- サービス名から担当スキルを逆引きするのは `aws-services-index`、Google Cloud のストレージは `gcp-storage`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/backup/service/2018-11-15/`、`models/backupsearch/service/2018-05-10/`、`models/backup-external/service/2026-01-01/` と `models/backup-gateway/service/2021-01-01/`、`models/datasync/service/2018-11-09/`、`models/drs/service/2020-02-26/`、`models/efs/service/2015-02-01/`、`models/fsx/service/2018-03-01/`、`models/glacier/service/2012-06-01/`、`models/snow-device-management/service/2021-08-04/`、`models/snowball/service/2016-06-30/`、`models/storage-gateway/service/2013-06-30/`、`models/transfer/service/2018-11-05/` 配下
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`docs.aws.amazon.com/service-authorization/latest/reference/`、`list_backup.html`・`list_backup-gateway.html`・`list_backupsearch.html`・`list_datasync.html`・`list_drs.html`・`list_efs.html`・`list_fsx.html`・`list_glacier.html`・`list_snow-device-management.html`・`list_snowball.html`・`list_storagegateway.html`・`list_transfer.html`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。`backup-external` には対応する節が無い
- glacier の `Availability` 行: `NoLongerSupportedException` の説明はモデル（Apache-2.0）。Developer Guide を引用した行だけ、Amazon Glacier Developer Guide の "API Reference for Amazon Glacier"（`amazon-glacier-api.html`）。snowball の `operations-1.md` の Notes は AWS Snowball Edge API Reference の "GetJobManifest"（`API_GetJobManifest.html`）・"GetJobUnlockCode"（`API_GetJobUnlockCode.html`）を引用、いずれも取得 2026-12-18（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の各モデルの `service-2.json` から `xform_name` で導出。AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `backup`・`backup-external`・`backup-gateway`・`backupsearch`・`datasync`・`drs`・`efs`・`fsx`・`glacier`・`snow-device-management`・`snowball`・`storagegateway`・`transfer` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と、glacier の `shapes-1.md`・`operations-1.md` にある Developer Guide を引用した `Availability` 行、snowball の `operations-1.md` の Notes が引用する API Reference 2 ページ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は現在のページに含まれない（ポリシー例・コード例なし）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
