---
name: aws-storage-other
description: >
  AWS (Amazon Web Services) の Backup・DataSync・Elastic Disaster Recovery・EFS・FSx・Glacier・Snowball・Storage Gateway・Transfer Family（backup・backup-external・backup-gateway・backupsearch・datasync・drs・efs・fsx・glacier・snow-device-management・snowball・storage-gateway・transfer）。CreateBackupPlan・StartBackupJob・StartRecovery・CreateFileSystem・CreateVault・ActivateGateway・StartFileTransfer、IAM アクション・boto3・CLI名
user-invocable: false
---

# aws-storage-other

AWS (Amazon Web Services) のその他のストレージ系スキル（Backup 系・DataSync・DRS・EFS・FSx・Glacier・Snow 系・Storage Gateway・Transfer）。機械生成の内容（API モデル 13 件と IAM アクション 15 ページ）はすべて収録済み。

- 収録済み（全 operation・データ型・エラー型。各 operation の入出力は `operations-N.md`、型は `shapes-N.md`）:
  - `backup`（`operations-1.md`〜`operations-3.md`・`shapes-1.md`・`shapes-2.md`）
  - `backup-external`・`backup-gateway`・`backupsearch`・`efs`・`glacier`・`snow-device-management`・`snowball`: 各 `operations-1.md`・`shapes-1.md`
  - `datasync`・`drs`: `operations-1.md`・`operations-2.md`・`shapes-1.md`。`drs` の `LaunchConfiguration`・`ReplicationConfiguration` などの応答型は各 operation の Response に展開済み
  - `fsx`: `operations-1.md`・`operations-2.md`・`shapes-1.md`〜`shapes-3.md`。`storage-gateway`: `operations-1.md`〜`operations-3.md`・`shapes-1.md`
  - `transfer`: `operations-1.md`・`operations-2.md`・`shapes-1.md`・`shapes-2.md`
- IAM アクション（`references/iam-actions/`、15 ページ）: `backup:`・`backup-gateway:`・`backup-external:`・`elasticfilesystem-endpoint:`・`backup-search:`（`backupsearch`）・`backup-storage:`（API モデルを持たない IAM のみの prefix）・`datasync:`・`drs:`・`elasticfilesystem:`（`efs`）・`fsx:`・`glacier:`・`snow-device-management:`・`snowball:`・`storagegateway:`（`storage-gateway`）・`transfer:`
- `IAM actions` 行は Service Authorization Reference 由来
- ポリシー例（JSON）がある IAM ページ: `glacier`・`snow-device-management`・`transfer`・`elasticfilesystem-endpoint`・`elasticfilesystem`・`storagegateway`・`backup`・`drs`・`backup-storage`・`datasync`・`fsx`・`snowball`
- 未収録: 手書きガイド（範囲は後日決定）

参照本文は英語（Smithy モデル等からの生成物）。`samples/` と `scripts/` は無い。

## ディレクトリ構成

```text
skills/aws-storage-other/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      backup/                # README + operations-1〜3 + shapes-1〜2
      backupsearch/          # README + operations-1 + shapes-1
      backup-external/       # README + operations-1 + shapes-1
      backup-gateway/        # README + operations-1 + shapes-1
      datasync/              # README + operations-1〜2 + shapes-1
      drs/                   # README + operations-1〜2 + shapes-1
      efs/                   # README + operations-1 + shapes-1
      fsx/                   # README + operations-1〜2 + shapes-1〜3
      glacier/               # README + operations-1 + shapes-1
      snow-device-management/  # README + operations-1 + shapes-1
      snowball/              # README + operations-1 + shapes-1
      storage-gateway/       # README + operations-1〜3 + shapes-1
      transfer/              # README + operations-1〜2 + shapes-1〜2
    iam-actions/             # 機械生成: Service Authorization Reference（README + 15）
```

## 探索手順

1. 下記マッピング表でモデルの README（例: `references/api/backup-gateway/README.md`）を探し、operation またはデータ型のページを特定する
2. 該当ページを Read する
3. IAM アクションは prefix からページを引く（`backup-search:` は `backup-search.md`、`elasticfilesystem:` は `elasticfilesystem.md`（API モデルは `efs`）、`storagegateway:` は `storagegateway.md`（API モデルは `storage-gateway`））

補足:
- operation は `operations-N.md` の `### <Operation>` 見出し（例: `CreateGateway`）で引ける（複数ページに分かれるモデルは README の表から引く）。データ型・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける（`backup` は `shapes-1.md`・`shapes-2.md`、`fsx` は `shapes-1.md`〜`shapes-3.md` に分割）
- `fsx`・`glacier`・`snow-device-management`・`snowball`・`storage-gateway`・`transfer` のデータ型は README に型名の表が無い（operation の表のみ）ため、各 `shapes-*.md` の `### <型名>` 見出しを grep で引く
- `glacier`（ボールト型の Amazon Glacier API）は新規の顧客を受け付けていない。`NoLongerSupportedException` の説明と Developer Guide の記述を `Availability` 行などに引用している。`storage-gateway` の `Availability` 行は、モデルの service の説明文（FSx File Gateway の新規受付終了）の引用
- `efs` の `CreateTags`・`DeleteTags`・`DescribeTags` は Notes に Deprecated とある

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
| AWS Transfer Family の operation（CreateServer・CreateUser・StartFileTransfer 等）の入出力・エラー、データ型 | api (transfer) | [transfer](references/api/transfer/README.md) |
| IAM アクション（15 prefix。ポリシー例のある prefix は冒頭の一覧を参照）、リソース型、条件キー | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- S3 は `aws-s3`、IAM ポリシー・STS は `aws-iam`、EBS ボリューム・スナップショットは `aws-ec2-compute`（`ebs` / `ec2` モデル）
- サービス名から担当スキルを逆引きするのは `aws-services-index`、Google Cloud のストレージは `gcp-storage`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/` 配下の 13 モデル（各ページの `source:` に版を記載）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`docs.aws.amazon.com/service-authorization/latest/reference/list_<prefix>.html`、IAM の 15 ページ分）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- glacier の `Availability` 行: `NoLongerSupportedException` の説明はモデル（Apache-2.0）。Developer Guide を引用した行だけ、Amazon Glacier Developer Guide の "API Reference for Amazon Glacier"（`amazon-glacier-api.html`）。snowball の `operations-1.md` の Notes は AWS Snowball Edge API Reference の "GetJobManifest"（`API_GetJobManifest.html`）・"GetJobUnlockCode"（`API_GetJobUnlockCode.html`）を引用、いずれも取得 2026-12-18（CC BY-SA 4.0）
- IAM ページのポリシー例（コードは MIT-0。取得日はページごと）: Amazon S3 Glacier Developer Guide の `amazonglacier/latest/dev/security_iam_id-based-policy-examples.html`（`glacier.md`）、Snowball の `snowball/latest/developer-guide/aws-sdm.html`（`snow-device-management.md`）、Transfer Family の `transfer/latest/userguide/security_iam_tag-based-policy-examples.html`（`transfer.md`）（`glacier.md`・`snow-device-management.md`・`transfer.md` は取得 2026-12-01）、Amazon EFS User Guide の `efs/latest/ug/efs-networking-policy-examples.html`（`elasticfilesystem-endpoint.md` は取得 2026-12-23、`elasticfilesystem.md` は取得 2026-12-24）、AWS Storage Gateway のドキュメントの `storagegateway/latest/vgw/DeletingASnapshot.html`（`storagegateway.md`、取得 2026-12-24）、AWS Backup Developer Guide の `aws-backup/latest/devguide/create-a-vault-access-policy.html`（`backup.md`）、Elastic Disaster Recovery User Guide の `drs/latest/userguide/supported-iam-actions-tagging.html`（`drs.md`）（`backup.md` と `drs.md` は取得 2026-12-24）、AWS Backup Developer Guide の `aws-backup/latest/devguide/create-a-vault.html`（`backup-storage.md`）、AWS DataSync User Guide の `datasync/latest/userguide/supported-iam-actions-tagging.html`（`datasync.md`）、Amazon FSx for NetApp ONTAP User Guide の `fsx/latest/ONTAPGuide/copy-backups.html`（`fsx.md`）、AWS Snowball Edge Developer Guide の `snowball/latest/developer-guide/access-control-managing-permissions.html`（`snowball.md`）（`backup-storage.md`・`datasync.md`・`fsx.md`・`snowball.md` は取得 2026-12-24）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の各モデルの `service-2.json` から `xform_name` で導出。AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `backup`・`backup-external`・`backup-gateway`・`backupsearch`・`datasync`・`drs`・`efs`・`fsx`・`glacier`・`snow-device-management`・`snowball`・`storagegateway`・`transfer` ページに載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/iam-actions/` のページ、`references/api/` ページの「IAM actions」行と、glacier の `shapes-1.md`・`operations-1.md` にある Developer Guide を引用した `Availability` 行、snowball の `operations-1.md` の Notes が引用する API Reference 2 ページ）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（MIT-0）は、`references/iam-actions/` のポリシー例（JSON）のみ。該当ページ: `glacier.md`・`snow-device-management.md`・`transfer.md`・`elasticfilesystem-endpoint.md`・`elasticfilesystem.md`・`storagegateway.md`・`backup.md`・`drs.md`・`backup-storage.md`・`datasync.md`・`fsx.md`・`snowball.md`
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換と `smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
