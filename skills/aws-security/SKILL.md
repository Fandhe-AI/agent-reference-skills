---
name: aws-security
description: >
  AWS (Amazon Web Services) の Certificate Manager(acm:RequestCertificate・DescribeCertificate・ExportCertificate・ImportCertificate・ACME endpoint・証明書inventory)、Private CA(acm-pca:CreateCertificateAuthority・IssueCertificate・RevokeCertificate)、CloudHSM(cloudhsm-v2:CreateCluster・InitializeCluster、cloudhsm Classic:CreateHapg)、continuum・detective・directory-service・directory-service-data・fms・guardduty・macie2
user-invocable: false
---

# aws-security

AWS (Amazon Web Services) のセキュリティ系スキル（部分版）。現時点では下記モデルの API のみ収録する。参照本文は英語（Smithy モデルからの生成物）。`samples/` と `scripts/` は本スキルに無い。

- 収録済み（全 operation とデータ型・エラー型）: `acm`・`acm-pca`・`cloudhsm-v2`・`cloudhsm`（Classic）・`continuum`・`detective`・`directory-service`・`directory-service-data`・`fms`・`guardduty`・`inspector`・`inspector-scan`・`inspector2`・`kms`
- データ型のみ（operation は未収録）: `macie2`（`shapes-1.md`・`shapes-2.md`）
- 未収録: 他のセキュリティ系モデル、IAM アクション（`references/iam-actions/`）、手書きガイド（範囲は未定）

## ディレクトリ構成

```text
skills/aws-security/
  SKILL.md
  LICENSE.md
  references/
    api/
      README.md
      acm/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
      acm-pca/
        README.md
        operations-1.md
        shapes-1.md
      cloudhsm/
        README.md
        operations-1.md
        shapes-1.md
      cloudhsm-v2/
        README.md
        operations-1.md
        shapes-1.md
      continuum/
        README.md
        operations-1.md
        shapes-1.md
        shapes-2.md
      detective/
        README.md
        operations-1.md
        shapes-1.md
      directory-service/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      directory-service-data/
        README.md
        operations-1.md
        shapes-1.md
      fms/
        README.md
        operations-1.md
        shapes-1.md
        shapes-2.md
      guardduty/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
        shapes-3.md
        shapes-4.md
        shapes-5.md
      inspector/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      inspector-scan/
        README.md
        operations-1.md
        shapes-1.md
      inspector2/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
        shapes-2.md
        shapes-3.md
      kms/
        README.md
        operations-1.md
        operations-2.md
        shapes-1.md
      macie2/
        README.md
        shapes-1.md
        shapes-2.md
```

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- 各モデルの operation は `references/api/<model>/README.md` の表から `operations-N.md` の `### <operation 名>` へ。データ型・エラー型は `shapes-N.md` の `### <型名>`
- `cloudhsm` は Classic で、CLI 名はモデル上 AWS CLI v2 に載らない

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| プライベート CA の作成・証明書の発行・失効・取得・監査レポート・リソースベースポリシー・タグの operation、データ型、エラー型を知りたい | api (acm-pca) | [references/api/acm-pca/README.md](references/api/acm-pca/README.md) |
| ACM の証明書の取得・インポート・エクスポート・削除・タグ・ACME endpoint・証明書 inventory・member account の operation、ステータス・種別・ドメイン検証などのデータ型、エラー型を知りたい | api (acm) | [references/api/acm/README.md](references/api/acm/README.md) |
| CloudHSM のクラスター・HSM・バックアップ・リソースポリシー・タグの operation、データ型を知りたい | api (cloudhsm-v2) | [references/api/cloudhsm-v2/README.md](references/api/cloudhsm-v2/README.md) |
| CloudHSM Classic の HAPG・HSM・Luna クライアント・タグの operation、データ型を知りたい | api (cloudhsm) | [references/api/cloudhsm/README.md](references/api/cloudhsm/README.md) |
| environment・collector・integration・code scan・finding・issue・resource policy の operation、データ型を知りたい | api (continuum) | [references/api/continuum/README.md](references/api/continuum/README.md) |
| behavior graph・member・invitation・investigation・datasource package・organization 管理者・タグの operation、データ型を知りたい | api (detective) | [references/api/detective/README.md](references/api/detective/README.md) |
| Microsoft AD・Simple AD・AD Connector の作成（`CreateMicrosoftAD`・`ConnectDirectory`）、trust（`CreateTrust`）、snapshot（`CreateSnapshot`）、共有（`ShareDirectory`）、LDAPS（`EnableLDAPS`）、スキーマ拡張（`StartSchemaExtension`）、ユーザーパスワードのリセット（`ResetUserPassword`）などの operation、データ型を知りたい | api (directory-service) | [references/api/directory-service/README.md](references/api/directory-service/README.md) |
| user・group・group member の作成・更新・削除・検索（`CreateUser`・`AddGroupMember`・`SearchUsers`）の operation、データ型を知りたい | api (directory-service-data) | [references/api/directory-service-data/README.md](references/api/directory-service-data/README.md) |
| Firewall Manager のポリシー・compliance・resource set・通知・管理者アカウントの operation（`PutPolicy`・`GetComplianceDetail`・`PutResourceSet`）、データ型を知りたい | api (fms) | [references/api/fms/README.md](references/api/fms/README.md) |
| GuardDuty の detector の作成・更新（`CreateDetector`・`UpdateDetector`）、finding の取得・一覧（`GetFindings`・`ListFindings`）、member の招待（`InviteMembers`）、マルウェアスキャン（`StartMalwareScan`）などの operation、データ型を知りたい | api (guardduty) | [references/api/guardduty/README.md](references/api/guardduty/README.md) |
| SBOM の脆弱性スキャン（`ScanSbom`）の operation、データ型を知りたい | api (inspector-scan) | [references/api/inspector-scan/README.md](references/api/inspector-scan/README.md) |
| Amazon Inspector Classic（`inspector`。AWS General Reference の full shutdown 表で End of Support Date は May 20, 2026。現行の Amazon Inspector は別モデルの `inspector2`）の assessment target・template・run（`CreateAssessmentTemplate`・`StartAssessmentRun`）、finding（`ListFindings`）、exclusion、event subscription、レポート（`GetAssessmentReport`）の operation、データ型を知りたい | api (inspector) | [references/api/inspector/README.md](references/api/inspector/README.md) |
| Amazon Inspector（`inspector2`）の有効化（`Enable`）、member（`AssociateMember`・`GetMember`）、filter（`CreateFilter`）、findings レポート（`CreateFindingsReport`）、SBOM エクスポート（`CreateSbomExport`）、CIS スキャン設定（`CreateCisScanConfiguration`）・findings の一覧（`ListFindings`）・coverage（`ListCoverage`）・オンデマンドスキャン（`StartOnDemandScan`）・CIS セッション（`StartCisSession`）・設定の更新（`UpdateConfiguration`・`UpdateOrganizationConfiguration`）の operation、データ型を知りたい | api (inspector2) | [references/api/inspector2/README.md](references/api/inspector2/README.md) |
| AWS Key Management Service（`kms`）の KMS key の作成・説明（`CreateKey`・`DescribeKey`）、暗号化・復号（`Encrypt`・`Decrypt`）、データキー生成（`GenerateDataKey`）、grant（`CreateGrant`・`RevokeGrant`）、署名・検証（`Sign`・`Verify`）、再暗号化（`ReEncrypt`）、削除の予約（`ScheduleKeyDeletion`）の operation、データ型・エラー型を知りたい | api (kms) | [references/api/kms/README.md](references/api/kms/README.md) |
| Amazon Macie 2（`macie2`）のデータ型・エラー型を知りたい（データ型のみ、operation は未収録） | api (macie2) | [references/api/macie2/README.md](references/api/macie2/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`、Amazon Cognito は `aws-cognito`、AWS サービス名から担当スキルの逆引きは `aws-services-index`。Google Cloud 側は `gcp-security`・`gcp-security-compliance`・`gcp-sdp-fraud-defense`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/acm-pca/service/2017-08-22/acm-pca-2017-08-22.json` 、`models/acm/service/2015-12-08/acm-2015-12-08.json`、`models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json`、`models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json`、`models/continuum/service/2022-07-26/continuum-2022-07-26.json`、`models/detective/service/2018-10-26/detective-2018-10-26.json`、`models/directory-service/service/2015-04-16/directory-service-2015-04-16.json`、`models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json`、`models/fms/service/2018-01-01/fms-2018-01-01.json`、`models/guardduty/service/2017-11-28/guardduty-2017-11-28.json`、`models/inspector-scan/service/2023-08-08/inspector-scan-2023-08-08.json`、`models/inspector/service/2016-02-16/inspector-2016-02-16.json`、`models/inspector2/service/2020-06-08/inspector2-2020-06-08.json`、`models/kms/service/2014-11-01/kms-2014-11-01.json`、`models/macie2/service/2020-01-01/macie2-2020-01-01.json`
- operation ページの `IAM actions` 行: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）。`references/iam-actions/` はまだ無い
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `acm-pca`・`acm`・`cloudhsmv2`・`continuum`・`detective`・`ds`・`ds-data`・`fms`・`guardduty`・`inspector`・`inspector-scan`・`inspector2`・`kms` ページに載るコマンドのみ（`cloudhsm` Classic は載らない）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` の本文由来の内容（`IAM actions` 行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（AWS ドキュメント由来のコード例・ポリシー例は無く、`references/api/` の fence はいずれも Smithy モデル由来で Apache-2.0）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
