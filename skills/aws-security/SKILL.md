---
name: aws-security
description: >
  AWS (Amazon Web Services) の KMS (kms)・Secrets Manager (secrets-manager / secretsmanager)・Certificate Manager(acm:RequestCertificate・ACME endpoint・証明書 inventory)、Private CA(acm-pca:CreateCertificateAuthority)、CloudHSM(cloudhsm-v2:CreateCluster、cloudhsm)、WAF (waf・wafv2)・shield・securityhub・guardduty・inspector2・macie2・securitylake・detective・fms・directory-service・directory-service-data・continuum API・型
user-invocable: false
---

# aws-security

AWS (Amazon Web Services) のセキュリティ系スキル。参照本文は英語（Smithy モデル・Service Authorization Reference 由来）。

収録済み: 下記 `references/api/` の 32 モデル全部の operation とデータ型・エラー型。
収録済み（IAM）: `references/iam-actions/` の全プレフィックス。
未収録: 手書きガイド（範囲は未定）。`samples/` と `scripts/` は無い。

## ディレクトリ構成

```text
skills/aws-security/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル（モデル名のディレクトリが 32）
      README.md
      <model>/               # README.md、operations-N.md、shapes-N.md
    iam-actions/             # 機械生成: Service Authorization Reference
      README.md              # 全 30 プレフィックス
      <prefix>.md
```

## 探索手順

1. 下記マッピング表でタスクに対応するモデルを探す
2. そのモデルの README.md から operation またはデータ型のページを特定する
3. 該当ページの `.md` を Read する

補足:
- operation は各モデルの README の表から `operations-N.md` へ、データ型・エラー型は `shapes-N.md` へ
- `cloudhsm`（Classic）は AWS CLI v2 に載らない
- IAM のアクション・リソース型・condition key → `references/iam-actions/README.md` からプレフィックスごとのページへ。プレフィックスはモデル名と違う場合がある（`ds` = `directory-service`、`ds-data` = `directory-service-data`、`secretsmanager` = `secrets-manager`）
- `cloudhsm` の IAM ページの対応表には `cloudhsm-v2` の operation、`signer` には `signer-data` の `GetRevocationStatus` も載る。`payment-cryptography` の IAM ページは、対応表ではなく Actions 表に `payment-cryptography-data` のアクション（`EncryptData` 等）が載る

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| 収録モデルの索引 | api | [references/api/README.md](references/api/README.md) |
| プライベート CA・証明書の発行・失効（`IssueCertificate`・`RevokeCertificate`） | api (acm-pca) | [acm-pca](references/api/acm-pca/README.md) |
| 証明書・ACME endpoint・証明書 inventory（`RequestCertificate`・`ExportCertificate`） | api (acm) | [acm](references/api/acm/README.md) |
| CloudHSM のクラスター・HSM・バックアップ（`CreateCluster`・`InitializeCluster`） | api (cloudhsm-v2) | [cloudhsm-v2](references/api/cloudhsm-v2/README.md) |
| CloudHSM Classic の HAPG・HSM（`CreateHapg`） | api (cloudhsm) | [cloudhsm](references/api/cloudhsm/README.md) |
| AWS Continuum の environment・collector・integration・code scan・pentest・target domain・supply chain policy・package decision・finding・issue・resource policy | api (continuum) | [continuum](references/api/continuum/README.md) |
| behavior graph・member・investigation | api (detective) | [detective](references/api/detective/README.md) |
| Microsoft AD・AD Connector（`CreateMicrosoftAD`・`ConnectDirectory`・`ShareDirectory`） | api (directory-service) | [directory-service](references/api/directory-service/README.md) |
| user・group・group member（`CreateUser`・`AddGroupMember`・`SearchUsers`） | api (directory-service-data) | [directory-service-data](references/api/directory-service-data/README.md) |
| Firewall Manager のポリシー・compliance・resource set（`PutPolicy`・`GetComplianceDetail`） | api (fms) | [fms](references/api/fms/README.md) |
| detector・finding・member（`CreateDetector`・`GetFindings`・`InviteMembers`） | api (guardduty) | [guardduty](references/api/guardduty/README.md) |
| Inspector Classic（End of Support は May 20, 2026。現行は `inspector2`）の assessment template・run（`StartAssessmentRun`） | api (inspector) | [inspector](references/api/inspector/README.md) |
| SBOM の脆弱性スキャン（`ScanSbom`） | api (inspector-scan) | [inspector-scan](references/api/inspector-scan/README.md) |
| Inspector の有効化（`Enable`）・member・filter・CIS スキャン・coverage（`ListCoverage`） | api (inspector2) | [inspector2](references/api/inspector2/README.md) |
| KMS key・暗号化・復号・grant・署名（`CreateKey`・`Encrypt`・`Decrypt`・`GenerateDataKey`） | api (kms) | [kms](references/api/kms/README.md) |
| Macie の有効化・分類ジョブ・カスタムデータ識別子・findings（`EnableMacie`・`CreateClassificationJob`） | api (macie2) | [macie2](references/api/macie2/README.md) |
| deployment・policy・rule・scope・template（`CreateDeployment`・`CreatePolicy`） | api (network-security-manager) | [network-security-manager](references/api/network-security-manager/README.md) |
| Payment Cryptography Control Plane の key・alias・レプリケーション（`CreateKey`・`ImportKey`） | api (payment-cryptography) | [payment-cryptography](references/api/payment-cryptography/README.md) |
| Payment Cryptography Data Plane の暗号化・復号・PIN・MAC（`EncryptData`・`DecryptData`） | api (payment-cryptography-data) | [payment-cryptography-data](references/api/payment-cryptography-data/README.md) |
| AD 向け Private CA コネクター・directory registration・テンプレート（`CreateDirectoryRegistration`・`CreateTemplate`） | api (pca-connector-ad) | [pca-connector-ad](references/api/pca-connector-ad/README.md) |
| SCEP コネクター・challenge（`CreateConnector`・`CreateChallenge`・`GetChallengePassword`） | api (pca-connector-scep) | [pca-connector-scep](references/api/pca-connector-scep/README.md) |
| secret の作成・取得・ローテーション（`CreateSecret`・`GetSecretValue`・`RotateSecret`・`PutResourcePolicy`） | api (secrets-manager) | [secrets-manager](references/api/secrets-manager/README.md) |
| Security Incident Response の case・membership（`CreateCase`・`UpdateCaseStatus`・`CloseCase`） | api (security-ir) | [security-ir](references/api/security-ir/README.md) |
| AWS Security Agent の agent space・pentest・code review（`CreateAgentSpace`・`CreatePentest`・`BatchGetFindings`） | api (securityagent) | [securityagent](references/api/securityagent/README.md) |
| Security Hub CSPM の finding・insight・standards・member（`BatchImportFindings`・`GetFindings`・`EnableSecurityHub`） | api (securityhub) | [securityhub](references/api/securityhub/README.md) |
| Security Lake の data lake・subscriber・log source（`CreateDataLake`・`CreateSubscriber`・`CreateAwsLogSource`） | api (securitylake) | [securitylake](references/api/securitylake/README.md) |
| Shield Advanced の protection・subscription・DDoS attack（`CreateProtection`・`CreateSubscription`・`DescribeAttack`） | api (shield) | [shield](references/api/shield/README.md) |
| AWS Signer の signing profile・signing job・失効（`PutSigningProfile`・`StartSigningJob`・`RevokeSignature`） | api (signer) | [signer](references/api/signer/README.md) |
| AWS Signer Data Plane の失効状態の確認（`GetRevocationStatus`） | api (signer-data) | [signer-data](references/api/signer-data/README.md) |
| Verified Permissions の policy store・policy・認可判定（`CreatePolicyStore`・`IsAuthorized`） | api (verifiedpermissions) | [verifiedpermissions](references/api/verifiedpermissions/README.md) |
| WAF Classic Regional の web ACL・rule・関連付け（`CreateWebACL`・`AssociateWebACL`） | api (waf-regional) | [waf-regional](references/api/waf-regional/README.md) |
| WAF Classic（CloudFront 向け）の web ACL・rate-based rule（`CreateWebACL`・`CreateRateBasedRule`） | api (waf) | [waf](references/api/waf/README.md) |
| WAFV2 の web ACL・rule group・ログ設定（`CreateWebACL`・`CreateRuleGroup`・`PutLoggingConfiguration`） | api (wafv2) | [wafv2](references/api/wafv2/README.md) |
| KMS・Secrets Manager・WAF・Shield・Security Hub・Security Lake・Signer・Verified Permissions・Payment Cryptography・ACM・CloudHSM・GuardDuty・Inspector・Macie 等の IAM アクションのアクセスレベル・リソース型・condition key、operation との対応 | iam-actions | [iam-actions](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`、Amazon Cognito は `aws-cognito`、AWS サービス名から担当スキルの逆引きは `aws-services-index`。Google Cloud 側は `gcp-security`・`gcp-security-compliance`・`gcp-sdp-fraud-defense`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`。版は各ページの `source:` に記載
- operation ページの `IAM actions` 行と IAM アクションページ（`references/iam-actions/`）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01、2026-12-23 または 2026-12-26（ページごと）（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）の `acm-pca`・`acm`・`cloudhsmv2`・`continuum`・`detective`・`ds`・`ds-data`・`fms`・`guardduty`・`inspector`・`inspector-scan`・`inspector2`・`kms`・`macie2`・`network-security-manager`・`payment-cryptography`・`payment-cryptography-data`・`pca-connector-ad`・`pca-connector-scep`・`secretsmanager`・`securityhub`・`securitylake`・`security-ir`・`securityagent`・`shield`・`signer`・`signer-data`・`verifiedpermissions`・`waf`・`waf-regional`・`wafv2` ページに載るコマンドのみ（`cloudhsm` Classic は載らない）

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- `docs.aws.amazon.com` の本文由来の内容（`references/iam-actions/` と `IAM actions` 行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`iam-actions/` のうち `inspector` 以外の全ページのポリシー例。各サービスのガイドと IAM User Guide、`waf`・`waf-regional` は AWS WAF Classic の API Reference（`PutPermissionPolicy`）の Markdown twin。取得日は 2026-12-01・2026-12-17・2026-12-24 のいずれかで、各ページの Notes の `Source:` 行に記載。`waf`・`waf-regional` はリソースベースのポリシー。`inspector` は例を載せず、`## Notes` に理由を記載）。`references/api/` の fence は Smithy モデル由来で Apache-2.0
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、ポリシー例のプレースホルダーの波括弧除去（対象のページには Adapted 行を記載）、トピック単位のページへの再構成、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
