---
name: aws-security
description: >
  AWS (Amazon Web Services) の Certificate Manager(acm:RequestCertificate・DescribeCertificate・ExportCertificate・ImportCertificate・ACME endpoint・証明書 inventory)、Private CA(acm-pca:CreateCertificateAuthority・IssueCertificate・RevokeCertificate)、CloudHSM(cloudhsm-v2:CreateCluster・InitializeCluster、cloudhsm Classic:CreateHapg)、continuum・detective・directory-service・directory-service-data・fms・guardduty API・型
user-invocable: false
---

# aws-security

AWS (Amazon Web Services) のセキュリティ系スキル（部分版）。現時点では下記モデルの API と、一部の IAM アクションを収録する。参照本文は英語（Smithy モデル・Service Authorization Reference 由来）。`samples/` と `scripts/` は本スキルに無い。

- 収録済み（全 operation とデータ型・エラー型）: `acm`・`acm-pca`・`cloudhsm-v2`・`cloudhsm`（Classic）・`continuum`・`detective`・`directory-service`・`directory-service-data`・`fms`・`guardduty`・`inspector`・`inspector-scan`・`inspector2`・`kms`・`macie2`・`network-security-manager`・`payment-cryptography`・`payment-cryptography-data`・`pca-connector-ad`・`pca-connector-scep`・`secrets-manager`・`security-ir`・`securityagent`（AWS Security Agent）・`securityhub`（Security Hub CSPM）・`securitylake`・`shield`（AWS Shield）・`signer`（AWS Signer）・`signer-data`（AWS Signer Data Plane）・`verifiedpermissions`（Amazon Verified Permissions）・`waf`（AWS WAF、CloudFront 向けの WAF Classic）・`waf-regional`（AWS WAF Regional、WAF Classic の Regional 版）・`wafv2`（AWS WAFV2）
- 収録済み（IAM、一部。`references/iam-actions/` のページ名）: `acm`・`acm-pca`・`cloudhsm`・`continuum`・`detective`・`ds`・`ds-data`・`fms`・`guardduty`・`inspector`・`inspector-scan`・`inspector2`・`inspector2-telemetry`・`kms`・`macie2`・`network-security-manager`
- 未収録: IAM アクションの残りのプレフィックス、手書きガイド（範囲は未定）

## ディレクトリ構成

```text
skills/aws-security/
  SKILL.md
  LICENSE.md
  references/api/
    README.md
    acm/  # README + operations-1〜2.md / shapes-1〜2.md
    acm-pca/  # README + operations-1.md / shapes-1.md
    cloudhsm/  # README + operations-1.md / shapes-1.md
    cloudhsm-v2/  # README + operations-1.md / shapes-1.md
    continuum/  # README + operations-1.md / shapes-1〜2.md
    detective/  # README + operations-1.md / shapes-1.md
    directory-service/  # README + operations-1〜2.md / shapes-1.md
    directory-service-data/  # README + operations-1.md / shapes-1.md
    fms/  # README + operations-1.md / shapes-1〜2.md
    guardduty/  # README + operations-1〜2.md / shapes-1〜5.md
    inspector/  # README + operations-1〜2.md / shapes-1.md
    inspector-scan/  # README + operations-1.md / shapes-1.md
    inspector2/  # README + operations-1〜2.md / shapes-1〜3.md
    kms/  # README + operations-1〜2.md / shapes-1.md
    macie2/  # README + operations-1〜2.md / shapes-1〜2.md
    network-security-manager/  # README + operations-1〜2.md / shapes-1.md
    payment-cryptography/  # README + operations-1.md / shapes-1.md
    payment-cryptography-data/  # README + operations-1.md / shapes-1.md
    pca-connector-ad/  # README + operations-1.md / shapes-1.md
    pca-connector-scep/  # README + operations-1.md / shapes-1.md
    secrets-manager/  # README + operations-1.md / shapes-1.md
    security-ir/  # README + operations-1.md / shapes-1.md
    securityagent/  # README + operations-1〜2.md / shapes-1〜2.md
    securityhub/  # README + operations-1〜4.md / shapes-1〜9.md
    securitylake/  # README + operations-1.md / shapes-1.md
    shield/  # README + operations-1.md / shapes-1.md
    signer/  # README + operations-1.md / shapes-1.md
    signer-data/  # README + operations-1.md / shapes-1.md
    verifiedpermissions/  # README + operations-1〜2.md / shapes-1.md
    waf/  # README + operations-1〜2.md / shapes-1.md
    waf-regional/  # README + operations-1〜2.md / shapes-1.md
    wafv2/  # README + operations-1〜2.md / shapes-1〜3.md
  references/iam-actions/  # 機械生成: Service Authorization Reference（部分）
    README.md
    <prefix>.md  # 上記 16 プレフィックス
```

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足: operation は各モデルの README の表から `operations-N.md` へ、データ型・エラー型は `shapes-N.md` へ。`cloudhsm`（Classic）は AWS CLI v2 に載らない

- IAM のアクション・リソース型・condition key → `references/iam-actions/README.md` からプレフィックスごとのページへ（プレフィックスは `ds` = モデル `directory-service`、`ds-data` = `directory-service-data` のようにモデル名と表記が違う場合がある。`cloudhsm` ページの対応表には `cloudhsm-v2` の operation も載る）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| プライベート CA・証明書の発行・失効の operation、データ型、エラー型を知りたい | api (acm-pca) | [references/api/acm-pca/README.md](references/api/acm-pca/README.md) |
| ACM の証明書・ACME endpoint・証明書 inventory の operation、データ型、エラー型を知りたい | api (acm) | [references/api/acm/README.md](references/api/acm/README.md) |
| CloudHSM のクラスター・HSM・バックアップの operation、データ型を知りたい | api (cloudhsm-v2) | [references/api/cloudhsm-v2/README.md](references/api/cloudhsm-v2/README.md) |
| CloudHSM Classic の HAPG・HSM の operation、データ型を知りたい | api (cloudhsm) | [references/api/cloudhsm/README.md](references/api/cloudhsm/README.md) |
| environment・collector・integration・code scan・finding・issue・resource policy の operation、データ型を知りたい | api (continuum) | [references/api/continuum/README.md](references/api/continuum/README.md) |
| behavior graph・member・investigation の operation、データ型を知りたい | api (detective) | [references/api/detective/README.md](references/api/detective/README.md) |
| Microsoft AD・Simple AD・AD Connector の作成（`CreateMicrosoftAD`・`ConnectDirectory`）、trust・snapshot・共有（`ShareDirectory`）などの operation、データ型を知りたい | api (directory-service) | [references/api/directory-service/README.md](references/api/directory-service/README.md) |
| user・group・group member の作成・更新・削除・検索（`CreateUser`・`AddGroupMember`・`SearchUsers`）の operation、データ型を知りたい | api (directory-service-data) | [references/api/directory-service-data/README.md](references/api/directory-service-data/README.md) |
| Firewall Manager のポリシー・compliance・resource set・通知・管理者アカウントの operation（`PutPolicy`・`GetComplianceDetail`・`PutResourceSet`）、データ型を知りたい | api (fms) | [references/api/fms/README.md](references/api/fms/README.md) |
| GuardDuty の detector の作成・更新（`CreateDetector`・`UpdateDetector`）、finding（`GetFindings`）、member（`InviteMembers`）などの operation、データ型を知りたい | api (guardduty) | [references/api/guardduty/README.md](references/api/guardduty/README.md) |
| SBOM の脆弱性スキャン（`ScanSbom`）の operation、データ型を知りたい | api (inspector-scan) | [references/api/inspector-scan/README.md](references/api/inspector-scan/README.md) |
| Amazon Inspector Classic（`inspector`。End of Support は May 20, 2026。現行は `inspector2`）の assessment template・run（`StartAssessmentRun`）、finding の operation、データ型を知りたい | api (inspector) | [references/api/inspector/README.md](references/api/inspector/README.md) |
| Amazon Inspector（`inspector2`）の有効化（`Enable`）、member・filter・findings レポート・SBOM エクスポート・CIS スキャン・coverage（`ListCoverage`）の operation、データ型を知りたい | api (inspector2) | [references/api/inspector2/README.md](references/api/inspector2/README.md) |
| AWS Key Management Service（`kms`）の KMS key の作成・説明（`CreateKey`・`DescribeKey`）、暗号化・復号（`Encrypt`・`Decrypt`）、`GenerateDataKey`、grant、署名・検証の operation、データ型・エラー型を知りたい | api (kms) | [references/api/kms/README.md](references/api/kms/README.md) |
| Amazon Macie（`macie2`）の有効化（`EnableMacie`）、分類ジョブ（`CreateClassificationJob`）、カスタムデータ識別子、許可リスト、findings（`GetFindings`）、member の operation、データ型・エラー型を知りたい | api (macie2) | [references/api/macie2/README.md](references/api/macie2/README.md) |
| AWS Network Security Manager（`network-security-manager`）の deployment・policy・rule・scope・template の作成（`CreateDeployment`・`CreatePolicy`・`CreateRule`）の operation、データ型・エラー型を知りたい | api (network-security-manager) | [references/api/network-security-manager/README.md](references/api/network-security-manager/README.md) |
| Payment Cryptography Control Plane（`payment-cryptography`）の key の作成・インポート（`CreateKey`・`ImportKey`）、alias、key のレプリケーション、MPA team の operation、データ型・エラー型を知りたい | api (payment-cryptography) | [references/api/payment-cryptography/README.md](references/api/payment-cryptography/README.md) |
| Payment Cryptography Data Plane（`payment-cryptography-data`）の暗号化・復号（`EncryptData`・`DecryptData`）、カード検証データ（`GenerateCardValidationData`）、PIN・MAC の operation、データ型・エラー型を知りたい | api (payment-cryptography-data) | [references/api/payment-cryptography-data/README.md](references/api/payment-cryptography-data/README.md) |
| Active Directory 向け Private CA コネクター（`pca-connector-ad`）・directory registration・SPN・証明書テンプレート・group access control entry の operation（`CreateDirectoryRegistration`・`CreateTemplate`）、データ型を知りたい | api (pca-connector-ad) | [references/api/pca-connector-ad/README.md](references/api/pca-connector-ad/README.md) |
| SCEP コネクター（`pca-connector-scep`）・challenge の operation（`CreateConnector`・`CreateChallenge`・`GetChallengePassword`）、データ型を知りたい | api (pca-connector-scep) | [references/api/pca-connector-scep/README.md](references/api/pca-connector-scep/README.md) |
| AWS Secrets Manager（`secrets-manager`）の secret の作成・取得・更新（`CreateSecret`・`GetSecretValue`・`PutSecretValue`）、ローテーション（`RotateSecret`）、レプリケーション（`ReplicateSecretToRegions`）、リソースベースポリシー（`PutResourcePolicy`）の operation、データ型・エラー型を知りたい | api (secrets-manager) | [references/api/secrets-manager/README.md](references/api/secrets-manager/README.md) |
| Security Incident Response（`security-ir`）の case の作成・更新・クローズ（`CreateCase`・`UpdateCaseStatus`・`CloseCase`）、case コメント（`CreateCaseComment`）、membership（`CreateMembership`）の operation、データ型を知りたい | api (security-ir) | [references/api/security-ir/README.md](references/api/security-ir/README.md) |
| AWS Security Agent（`securityagent`）の agent space の作成（`CreateAgentSpace`）、pentest（`CreatePentest`）、code review（`CreateCodeReview`）、threat model（`CreateThreatModel`）、findings の取得（`BatchGetFindings`）の operation、データ型を知りたい | api (securityagent) | [references/api/securityagent/README.md](references/api/securityagent/README.md) |
| Security Hub CSPM（`securityhub`）の `BatchImportFindings`・`BatchUpdateFindings`・`CreateInsight`・`EnableSecurityHub`・`DescribeHub`・`GetEnabledStandards`・`GetFindings`・`GetInsights`・`InviteMembers`・`UpdateStandardsControl` とデータ型（`shapes-1〜9.md`）を知りたい | api (securityhub) | [references/api/securityhub/README.md](references/api/securityhub/README.md) |
| Amazon Security Lake（`securitylake`）の data lake の作成（`CreateDataLake`）、subscriber（`CreateSubscriber`）、log source（`CreateAwsLogSource`）、委任管理者の operation、データ型を知りたい | api (securitylake) | [references/api/securitylake/README.md](references/api/securitylake/README.md) |
| AWS Shield（`shield`）の Shield Advanced の protection・protection group・subscription・DRT access・DDoS attack の operation（`CreateProtection`・`CreateSubscription`・`DescribeAttack`）、データ型・エラー型を知りたい | api (shield) | [references/api/shield/README.md](references/api/shield/README.md) |
| AWS Signer（`signer`）の signing profile・signing job・署名の失効（`PutSigningProfile`・`StartSigningJob`・`SignPayload`・`RevokeSignature`）の operation、データ型を知りたい | api (signer) | [references/api/signer/README.md](references/api/signer/README.md) |
| AWS Signer Data Plane（`signer-data`）の署名済みアーティファクトの失効状態の確認（`GetRevocationStatus`）の operation、データ型を知りたい | api (signer-data) | [references/api/signer-data/README.md](references/api/signer-data/README.md) |
| Amazon Verified Permissions（`verifiedpermissions`）の policy store・policy の作成（`CreatePolicyStore`・`CreatePolicy`）、スキーマ（`PutSchema`）、認可判定（`IsAuthorized`・`IsAuthorizedWithToken`）の operation、データ型・エラー型を知りたい | api (verifiedpermissions) | [references/api/verifiedpermissions/README.md](references/api/verifiedpermissions/README.md) |
| AWS WAF Regional（`waf-regional`、WAF Classic）の web ACL・rule・IP set の作成（`CreateWebACL`・`CreateRule`・`CreateIPSet`）、ALB・API Gateway stage への web ACL の関連付け（`AssociateWebACL`）の operation、データ型・エラー型を知りたい | api (waf-regional) | [references/api/waf-regional/README.md](references/api/waf-regional/README.md) |
| AWS WAF（`waf`、WAF Classic、CloudFront 向け）の web ACL・rate-based rule の作成・更新（`CreateWebACL`・`UpdateWebACL`・`CreateRateBasedRule`）、サンプルリクエストの取得（`GetSampledRequests`）の operation、データ型・エラー型を知りたい | api (waf) | [references/api/waf/README.md](references/api/waf/README.md) |
| AWS WAFV2（`wafv2`）の web ACL・rule group の作成・更新（`CreateWebACL`・`UpdateWebACL`・`CreateRuleGroup`）、リソースへの web ACL の関連付け（`AssociateWebACL`）、ログ設定（`PutLoggingConfiguration`）の operation、データ型・エラー型を知りたい | api (wafv2) | [references/api/wafv2/README.md](references/api/wafv2/README.md) |
| ACM・Private CA・CloudHSM・Detective・Directory Service・Firewall Manager・GuardDuty・Inspector・KMS・Macie・Network Security Manager 等の IAM アクションのアクセスレベル・リソース型・condition key、operation との対応 | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`、Amazon Cognito は `aws-cognito`、AWS サービス名から担当スキルの逆引きは `aws-services-index`。Google Cloud 側は `gcp-security`・`gcp-security-compliance`・`gcp-sdp-fraud-defense`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`。版は `acm-pca` 2017-08-22、`acm` 2015-12-08、`cloudhsm-v2` 2017-04-28、`cloudhsm` 2014-05-30、`continuum` 2022-07-26、`detective` 2018-10-26、`directory-service` 2015-04-16、`directory-service-data` 2023-05-31、`fms` 2018-01-01、`guardduty` 2017-11-28、`inspector-scan` 2023-08-08、`inspector` 2016-02-16、`inspector2` 2020-06-08、`kms` 2014-11-01、`macie2` 2020-01-01、`network-security-manager` 2025-10-30、`payment-cryptography` 2021-09-14、`payment-cryptography-data` 2022-02-03、`pca-connector-ad` 2018-05-10、`pca-connector-scep` 2018-05-10、`secrets-manager` 2017-10-17、`security-ir` 2018-05-10、`securityagent` 2025-09-06、`securityhub` 2018-10-26、`securitylake` 2018-05-10、`shield` 2016-06-02、`signer` 2017-08-25、`signer-data` 2017-08-25、`verifiedpermissions` 2021-12-01、`waf` 2015-08-24、`waf-regional` 2016-11-28、`wafv2` 2019-07-29
- operation ページの `IAM actions` 行と IAM アクションページ（`references/iam-actions/`）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `acm-pca`・`acm`・`cloudhsmv2`・`continuum`・`detective`・`ds`・`ds-data`・`fms`・`guardduty`・`inspector`・`inspector-scan`・`inspector2`・`kms`・`macie2`・`network-security-manager`・`payment-cryptography`・`payment-cryptography-data`・`pca-connector-ad`・`pca-connector-scep`・`secretsmanager`・`securityhub`・`securitylake`・`security-ir`・`securityagent`・`shield`・`signer`・`signer-data`・`verifiedpermissions`・`waf`・`waf-regional`・`wafv2` ページに載るコマンドのみ（`cloudhsm` Classic は載らない）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` の本文由来の内容（`references/iam-actions/` と `IAM actions` 行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`iam-actions/` の `acm`・`cloudhsm`・`detective`・`fms`・`guardduty`・`inspector2`・`kms`・`network-security-manager` のポリシー例。各サービスのユーザーガイドと IAM User Guide の Markdown twin、取得 2026-12-01。`detective`・`guardduty` は取得 2026-12-17）。`references/api/` の fence は Smithy モデル由来で Apache-2.0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、ポリシー例のプレースホルダーの波括弧除去、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
