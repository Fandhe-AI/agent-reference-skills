---
name: gcp-security
description: >
  Google Cloud (GCP) の Cloud KMS・Secret Manager・Parameter Manager・Certificate Manager・CA Service (CAS)・IAP・VPC Service Controls・Access Context Manager・Cloud Armor・Cloud HSM・Cloud EKM・Autokey・CMEK・Public CA・Chrome Enterprise Premium (旧 BeyondCorp)・Binary Authorization・Artifact Analysis (旧 Container Analysis)・On-Demand Scanning・Assured OSS・Identity Platform・Web Risk。SCC 等は gcp-security-compliance。
user-invocable: false
---

# gcp-security

Google Cloud (GCP) のセキュリティ基盤スキル（鍵・秘密情報・証明書・アクセス境界・エッジ防御・ソフトウェアサプライチェーン）。Cloud KMS（鍵・key ring・保護レベル・Cloud HSM（Single-tenant / Bare Metal）・Cloud EKM・鍵のインポート・Autokey・CMEK）、Secret Manager（global / regional secrets・ローテーション）、Parameter Manager、Certificate Manager（Google マネージド証明書・trust config・Public CA・2nd gen）、Certificate Authority Service（CA プール・ルート CA・証明書リクエスト）、Public CA（`gcloud publicca`）を扱う。アクセス制御は Identity-Aware Proxy（IAP。有効化・署名付きヘッダー・TCP 転送・オンプレミス・外部 ID）、Chrome Enterprise Premium（旧 BeyondCorp Enterprise。証明書ベースのアクセス・Endpoint Verification）、Access Context Manager（アクセスレベル・アクセスポリシー）、VPC Service Controls（サービス境界・上り / 下りルール・ドライラン）、Cloud Armor（セキュリティポリシー・WAF・レート制限・Adaptive Protection・bot 管理・DDoS 対策）。サプライチェーンは Binary Authorization、Artifact Analysis（旧 Container Analysis。Container Scanning・On-Demand Scanning・SBOM・VEX）、Assured Open Source Software、Software Supply Chain Security。加えて Identity Platform（CIAM）と Web Risk のガイドと、gcloud 11 グループ・REST（Discovery）13 API・IAM ロール 15 サービスを収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。`pam`（Privileged Access Manager）と `fault-testing`（Fault Injection Testing）の gcloud は本スキルの機械生成ページのみで、ガイドは持たない（PAM のガイドは `gcp-foundation`）。

**Security Command Center（SCC）・Security posture・Web Security Scanner・Model Armor・Assured Workloads・Access Approval / Access Transparency・Key Access Justifications・Audit Manager・Compliance Manager・Sovereign Controls by Partners は姉妹スキル `gcp-security-compliance`**（`gcloud scc` / `assured` / `access-approval` / `audit-manager` / `compliance-manager` / `model-armor` / `web-security-scanner` / `workspace-key-access` もそちら）。

## ディレクトリ構成

```text
skills/gcp-security/
  SKILL.md
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0、取得 2026-11-14
      README.md
      access-context-manager/
        README.md                 # gcloud access-context-manager（policies・levels・perimeters・authorized-orgs・cloud-bindings 等）
        access-context-manager-<group>.md
      beyondcorp/
        README.md                 # gcloud beyondcorp（Chrome Enterprise Premium / 旧 BeyondCorp Enterprise）
        beyondcorp-<group>.md
      certificate-manager/
        README.md                 # gcloud certificate-manager（certificates・maps・dns-authorizations・issuance-configs・trust-configs 等）
        certificate-manager-<group>.md
      fault-testing/
        README.md                 # gcloud fault-testing（alpha のみ: experiments・experiment-templates・exclusion-windows・validations）
        fault-testing-<group>.md
      iap/
        README.md                 # gcloud iap（oauth-brands / oauth-clients / settings / tcp / web 等）
        iap-<group>.md
      kms/
        README.md                 # gcloud kms（keyrings・keys・import-jobs・ekm-connections・ekm-config・autokey-config・key-handles・inventory・kaj-config 等。Key Access Justifications のガイドは gcp-security-compliance）
        kms-<group>.md
      pam/
        README.md                 # gcloud pam（entitlements・grants・settings・operations・check-onboarding-status）
        pam-<group>.md
      parametermanager/
        README.md                 # gcloud parametermanager
        parametermanager-<group>.md
      privateca/
        README.md                 # gcloud privateca（pools・roots・subordinates・certificates・templates 等）
        privateca-<group>.md
      publicca/
        README.md                 # gcloud publicca（external-account-keys）
        publicca-<group>.md
      secrets/
        README.md                 # gcloud secrets（create・versions・add-iam-policy-binding 等）
        secrets-<group>.md
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14
      README.md
      <service>.md                # accesscontextmanager / assuredoss / beyondcorp / binaryauthorization / certificatemanager / cloudkms / containeranalysis / containerscanning / iap / ondemandscanning / parametermanager / privateca / privilegedaccessmanager / publicca / secretmanager
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14
      README.md
      <api>/
        README.md                 # accesscontextmanager / beyondcorp / binaryauthorization / certificatemanager / cloudkms / containeranalysis / iap / ondemandscanning / parametermanager / privateca / publicca / secretmanager / webrisk
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14
      README.md
      <api>/
        README.md                 # rest/ と同じ 13 API
        <api>.md
    kms-concepts/                 # 公式ガイド由来（手書き）: Cloud KMS の概要・リソース階層・鍵の状態・保護レベル・エンベロープ暗号化・ローテーション・アルゴリズム・署名・MAC・KEM・割り当て
      README.md
      <page>.md                   # 例: key-management-service.md / protection-levels.md / algorithms.md
    kms-key-operations/           # key ring の作成・暗号化と復号・鍵バージョンの破棄と復元・破棄の制御
      README.md
      <page>.md
    kms-hsm-ekm-import/           # Single-tenant Cloud HSM・Bare Metal HSM・構成証明・Cloud EKM・鍵のインポート
      README.md
      <page>.md
    kms-cmek-autokey/             # CMEK・推奨事項・CMEK 対応サービス・Autokey
      README.md
      <page>.md
    secret-manager/               # Secret Manager: 概要・ベストプラクティス・レプリケーション・ローテーション・regional secrets
      README.md
      <page>.md
    parameter-manager/            # Parameter Manager: 概要・環境準備・パラメータの作成・テンプレート
      README.md
      <page>.md
    certificate-manager/          # Certificate Manager: コアコンポーネント・ドメイン認可・デプロイ・trust config・Public CA・2nd gen
      README.md
      <page>.md                   # 例: v2-overview.md
    certificate-authority-service/  # CA Service: 概念・CA プール・ルート CA・gcloud による証明書リクエスト
      README.md
      <page>.md
    iap-overview-setup/           # IAP の概要・Compute Engine / Cloud Run / GKE / App Engine での有効化・アクセス管理・OAuth 構成
      README.md
      <page>.md
    iap-app-authentication/       # 署名付きヘッダーの検証・プログラムによる認証・セッション・クエリパラメータとヘッダー
      README.md
      <page>.md
    iap-tcp-external-identities/  # TCP 転送・オンプレミスアプリ・外部 ID・Workforce Identity Federation・FAQ
      README.md
      <page>.md
    chrome-enterprise-premium/    # Chrome Enterprise Premium・証明書ベースのアクセス（CBA）・Endpoint Verification
      README.md
      <page>.md
    access-context-manager/       # アクセスレベル・アクセスポリシー・スコープ付きポリシー・アクセスバインディング
      README.md
      <page>.md
    vpc-service-controls-concepts/  # VPC-SC の概要・サービス境界・上り / 下りルール・restricted VIP・割り当て
      README.md
      <page>.md
    vpc-service-controls-perimeters/  # 境界の作成と管理・ドライラン・限定公開接続・トラブルシューティング・境界ブリッジ
      README.md
      <page>.md
    cloud-armor-security-policies/  # Cloud Armor の概要・セキュリティポリシー・ルール言語・階層型ポリシー・ネットワークエッジポリシー
      README.md
      <page>.md
    cloud-armor-waf-ddos-bots/    # WAF・レート制限・Adaptive Protection・bot 管理・高度なネットワーク DDoS・Armor Enterprise・脅威インテリジェンス
      README.md
      <page>.md
    binary-authorization/         # Binary Authorization: 概念・構成証明・ポリシー YAML・継続的検証（CV）・legacy CV の廃止
      README.md
      <page>.md                   # 例: deprecation-cv-project-singleton-policy.md
    artifact-analysis/            # Artifact Analysis: コンテナスキャン・On-Demand Scanning・メタデータ・SBOM・脆弱性・VEX
      README.md
      <page>.md
    software-supply-chain/        # Assured Open Source Software・Software Supply Chain Security
      README.md
      <page>.md
    identity-platform/            # Identity Platform: 認証の概念・ユーザー管理・マルチテナンシー・ブロッキング関数・OIDC・Admin SDK
      README.md
      <page>.md
    web-risk/                     # Web Risk: Lookup / Update / Evaluate / Submission API・URL ハッシュ・ローカル DB・ブランドフィッシング対策
      README.md
      <page>.md
```

`references/gcloud/` が担当する gcloud グループ（11）: `access-context-manager` / `beyondcorp` / `certificate-manager` / `fault-testing` / `iap` / `kms` / `pam` / `parametermanager` / `privateca` / `publicca` / `secrets`。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS のみ（各ページ冒頭に明記）。`fault-testing` は README 上 alpha コマンドのみ。

`references/rest/` `references/rest-schemas/` の API（13）: `accesscontextmanager` / `beyondcorp` / `binaryauthorization` / `certificatemanager` / `cloudkms` / `containeranalysis` / `iap` / `ondemandscanning` / `parametermanager` / `privateca` / `publicca` / `secretmanager` / `webrisk`。

`references/iam/` のサービス（15）: `accesscontextmanager` / `assuredoss` / `beyondcorp`（Chrome Enterprise Premium）/ `binaryauthorization` / `certificatemanager` / `cloudkms` / `containeranalysis`（Artifact Analysis）/ `containerscanning` / `iap` / `ondemandscanning` / `parametermanager` / `privateca` / `privilegedaccessmanager` / `publicca` / `secretmanager`。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/README.md` からグループの README（例: `references/gcloud/kms/README.md`）→ グループページ・コマンドページを引く。`pam` と `fault-testing` は機械生成ページのみ（ガイドなし）。Cloud Armor の `gcloud compute security-policies` / `org-security-policies`、`gcloud compute ssl-certificates`、`gcloud compute start-iap-tunnel`、`gcloud compute ssh --tunnel-through-iap` は `gcp-compute`、Binary Authorization の `gcloud container binauthz` は `gcp-gke`
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は上記 13 API。Cloud Armor の security policy の REST は Compute REST（`gcp-compute`）、Identity Platform の REST（`identitytoolkit`）は `gcp-foundation`
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く。ロール ID（例: `roles/cloudkms.cryptoKeyEncrypterDecrypter`）で `references/iam/` 配下を grep して該当ファイルを特定する。`roles/compute.securityAdmin` 等の `roles/compute.*` は `gcp-compute`
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. Cloud KMS は 4 カテゴリ、IAP は 3 カテゴリ、VPC Service Controls と Cloud Armor は 2 カテゴリに分かれる。概念か操作かで選ぶ
6. 非推奨を確認するときは、下記「鮮度・ライセンス・既知の制約」に挙げたページを引く
7. SCC・Assured Workloads・Access Approval 等は `gcp-security-compliance`

`samples/` と `scripts/` は本スキルに無い。コマンドは `references/gcloud/` を引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| gcloud のコマンド・フラグを調べたい（11 グループ） | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `gcloud kms`（keyrings・keys・import-jobs・ekm-connections・inventory）のフラグを調べたい | gcloud/kms | [references/gcloud/kms/README.md](references/gcloud/kms/README.md) |
| `gcloud secrets`（シークレット・バージョン・IAM）のフラグを調べたい | gcloud/secrets | [references/gcloud/secrets/README.md](references/gcloud/secrets/README.md) |
| `gcloud parametermanager` のフラグを調べたい | gcloud/parametermanager | [references/gcloud/parametermanager/README.md](references/gcloud/parametermanager/README.md) |
| `gcloud certificate-manager`（certificates・maps・dns-authorizations・issuance-configs・trust-configs）のフラグを調べたい | gcloud/certificate-manager | [references/gcloud/certificate-manager/README.md](references/gcloud/certificate-manager/README.md) |
| `gcloud privateca`（CA プール・ルート CA・従属 CA・証明書）のフラグを調べたい | gcloud/privateca | [references/gcloud/privateca/README.md](references/gcloud/privateca/README.md) |
| `gcloud publicca`（external-account-keys）のフラグを調べたい | gcloud/publicca | [references/gcloud/publicca/README.md](references/gcloud/publicca/README.md) |
| `gcloud access-context-manager`（policies・levels・perimeters）のフラグを調べたい | gcloud/access-context-manager | [references/gcloud/access-context-manager/README.md](references/gcloud/access-context-manager/README.md) |
| `gcloud iap`（settings・tcp・web・oauth）のフラグを調べたい | gcloud/iap | [references/gcloud/iap/README.md](references/gcloud/iap/README.md) |
| `gcloud beyondcorp`（Chrome Enterprise Premium）のフラグを調べたい | gcloud/beyondcorp | [references/gcloud/beyondcorp/README.md](references/gcloud/beyondcorp/README.md) |
| `gcloud pam`（Privileged Access Manager の entitlements・grants）のコマンドを調べたい | gcloud/pam | [references/gcloud/pam/README.md](references/gcloud/pam/README.md) |
| `gcloud fault-testing`（alpha: experiments・experiment-templates・exclusion-windows・validations）を調べたい | gcloud/fault-testing | [references/gcloud/fault-testing/README.md](references/gcloud/fault-testing/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/cloudkms.*` / `roles/secretmanager.*` / `roles/iap.*` / `roles/privateca.*` / `roles/accesscontextmanager.*` 等） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| 各 API のメソッド | rest/accesscontextmanager、rest/beyondcorp、rest/binaryauthorization、rest/certificatemanager、rest/cloudkms、rest/containeranalysis、rest/iap、rest/ondemandscanning、rest/parametermanager、rest/privateca、rest/publicca、rest/secretmanager、rest/webrisk | [references/rest/cloudkms/README.md](references/rest/cloudkms/README.md)、[references/rest/secretmanager/README.md](references/rest/secretmanager/README.md)、[references/rest/parametermanager/README.md](references/rest/parametermanager/README.md)、[references/rest/certificatemanager/README.md](references/rest/certificatemanager/README.md)、[references/rest/privateca/README.md](references/rest/privateca/README.md)、[references/rest/publicca/README.md](references/rest/publicca/README.md)、[references/rest/iap/README.md](references/rest/iap/README.md)、[references/rest/beyondcorp/README.md](references/rest/beyondcorp/README.md)、[references/rest/accesscontextmanager/README.md](references/rest/accesscontextmanager/README.md)、[references/rest/binaryauthorization/README.md](references/rest/binaryauthorization/README.md)、[references/rest/containeranalysis/README.md](references/rest/containeranalysis/README.md)、[references/rest/ondemandscanning/README.md](references/rest/ondemandscanning/README.md)、[references/rest/webrisk/README.md](references/rest/webrisk/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型 | rest-schemas/`<api>`（rest/ と同じ 13 API） | [references/rest-schemas/cloudkms/README.md](references/rest-schemas/cloudkms/README.md)、[references/rest-schemas/secretmanager/README.md](references/rest-schemas/secretmanager/README.md)、[references/rest-schemas/parametermanager/README.md](references/rest-schemas/parametermanager/README.md)、[references/rest-schemas/certificatemanager/README.md](references/rest-schemas/certificatemanager/README.md)、[references/rest-schemas/privateca/README.md](references/rest-schemas/privateca/README.md)、[references/rest-schemas/publicca/README.md](references/rest-schemas/publicca/README.md)、[references/rest-schemas/iap/README.md](references/rest-schemas/iap/README.md)、[references/rest-schemas/beyondcorp/README.md](references/rest-schemas/beyondcorp/README.md)、[references/rest-schemas/accesscontextmanager/README.md](references/rest-schemas/accesscontextmanager/README.md)、[references/rest-schemas/binaryauthorization/README.md](references/rest-schemas/binaryauthorization/README.md)、[references/rest-schemas/containeranalysis/README.md](references/rest-schemas/containeranalysis/README.md)、[references/rest-schemas/ondemandscanning/README.md](references/rest-schemas/ondemandscanning/README.md)、[references/rest-schemas/webrisk/README.md](references/rest-schemas/webrisk/README.md) |
| Cloud KMS の概念（リソース階層・鍵の状態・保護レベル SOFTWARE / HSM / EXTERNAL・エンベロープ暗号化・ローテーション・アルゴリズム・署名・MAC・割り当て） | kms-concepts | [references/kms-concepts/README.md](references/kms-concepts/README.md) |
| key ring の作成・対称鍵の暗号化と復号・鍵バージョンの破棄と復元・破棄の制御 | kms-key-operations | [references/kms-key-operations/README.md](references/kms-key-operations/README.md) |
| Cloud HSM（Single-tenant / Bare Metal）・鍵の構成証明・Cloud EKM の接続とアーキテクチャ・鍵のインポート | kms-hsm-ekm-import | [references/kms-hsm-ekm-import/README.md](references/kms-hsm-ekm-import/README.md) |
| CMEK の仕組みと推奨事項・CMEK 対応サービス・Autokey の有効化とリソース作成 | kms-cmek-autokey | [references/kms-cmek-autokey/README.md](references/kms-cmek-autokey/README.md) |
| Secret Manager のシークレット作成とアクセス・レプリケーション・ローテーション・regional secrets・ロケーション | secret-manager | [references/secret-manager/README.md](references/secret-manager/README.md) |
| Parameter Manager のパラメータ作成・テンプレート（シークレット参照の構文） | parameter-manager | [references/parameter-manager/README.md](references/parameter-manager/README.md) |
| Certificate Manager の証明書・証明書マップ・DNS 認証・trust config（mTLS）・Public CA・2nd gen | certificate-manager | [references/certificate-manager/README.md](references/certificate-manager/README.md) |
| Certificate Authority Service の CA プール・ルート CA・発行ポリシー・証明書のリクエスト | certificate-authority-service | [references/certificate-authority-service/README.md](references/certificate-authority-service/README.md) |
| IAP の概要・Compute Engine / Cloud Run / GKE / App Engine での有効化・アクセス管理・カスタム OAuth・Google 管理の OAuth クライアント | iap-overview-setup | [references/iap-overview-setup/README.md](references/iap-overview-setup/README.md) |
| IAP の署名付きヘッダー（`x-goog-iap-jwt-assertion`）検証・プログラムによる認証・セッション | iap-app-authentication | [references/iap-app-authentication/README.md](references/iap-app-authentication/README.md) |
| IAP の TCP 転送・オンプレミスアプリ・外部 ID（Identity Platform 連携）・Workforce Identity Federation との併用 | iap-tcp-external-identities | [references/iap-tcp-external-identities/README.md](references/iap-tcp-external-identities/README.md) |
| Chrome Enterprise Premium（旧 BeyondCorp Enterprise）・証明書ベースのアクセス（CBA）・Endpoint Verification・デバイスのアクセスレベル | chrome-enterprise-premium | [references/chrome-enterprise-premium/README.md](references/chrome-enterprise-premium/README.md) |
| Access Context Manager のアクセスレベル（基本 / カスタム）・アクセスポリシー・スコープ付きポリシー・アクセスバインディング | access-context-manager | [references/access-context-manager/README.md](references/access-context-manager/README.md) |
| VPC Service Controls のサービス境界・上り / 下りルール・restricted VIP・対応 ID・アクセスレベルの設計・割り当て | vpc-service-controls-concepts | [references/vpc-service-controls-concepts/README.md](references/vpc-service-controls-concepts/README.md) |
| サービス境界の作成と管理・ドライランモード・限定公開接続・エラーのトラブルシューティング・境界ブリッジ | vpc-service-controls-perimeters | [references/vpc-service-controls-perimeters/README.md](references/vpc-service-controls-perimeters/README.md) |
| Cloud Armor のセキュリティポリシー・ルール言語（CEL）・階層型ポリシー・ネットワークエッジポリシー・ベストプラクティス | cloud-armor-security-policies | [references/cloud-armor-security-policies/README.md](references/cloud-armor-security-policies/README.md) |
| Cloud Armor の WAF ルール・レート制限・Adaptive Protection・bot 管理・高度なネットワーク DDoS 対策・Armor Enterprise・脅威インテリジェンス | cloud-armor-waf-ddos-bots | [references/cloud-armor-waf-ddos-bots/README.md](references/cloud-armor-waf-ddos-bots/README.md) |
| Binary Authorization のポリシー YAML・構成証明（attestation）・継続的検証（CV）・legacy CV の廃止 | binary-authorization | [references/binary-authorization/README.md](references/binary-authorization/README.md) |
| Artifact Analysis のコンテナスキャン・On-Demand Scanning・SBOM・脆弱性の調査・note / occurrence・VEX | artifact-analysis | [references/artifact-analysis/README.md](references/artifact-analysis/README.md) |
| Assured Open Source Software・Software Supply Chain Security（攻撃ベクトル・ビルド / デプロイ / ソースの保護） | software-supply-chain | [references/software-supply-chain/README.md](references/software-supply-chain/README.md) |
| Identity Platform の認証の概念・メールログイン・ブロッキング関数・OIDC・マルチテナンシー・Admin SDK | identity-platform | [references/identity-platform/README.md](references/identity-platform/README.md) |
| Web Risk の Lookup / Update / Evaluate / Submission API・URL ハッシュ・ローカル DB・ブランドフィッシング対策 | web-risk | [references/web-risk/README.md](references/web-risk/README.md) |

## 他スキルとの使い分け

- `gcp-security-compliance` — Security Command Center（SCC）とその各サービス・Security posture・Web Security Scanner・Model Armor・Assured Workloads（Cloud Controls を含む）・Access Approval / Access Transparency・Key Access Justifications・Audit Manager・Compliance Manager・Sovereign Controls by Partners と、`gcloud scc` / `assured` / `access-approval` / `audit-manager` / `compliance-manager` / `model-armor` / `web-security-scanner` / `workspace-key-access`。本スキルは鍵・秘密情報・証明書・アクセス境界・エッジ防御・サプライチェーン
- `gcp-compute` — `gcloud compute security-policies` / `org-security-policies`（Cloud Armor のポリシーのリソース）・`gcloud compute ssl-certificates`・`start-iap-tunnel`・`ssh --tunnel-through-iap`・Compute REST・`roles/compute.*`、Shielded VM / Confidential Computing。本スキルは Cloud Armor・IAP・Certificate Manager の概念とガイド
- `gcp-gke` — `gcloud container binauthz`・GKE のセキュリティ・クラスターでの Binary Authorization の強制。本スキルは Binary Authorization の概念・ポリシー・構成証明
- `gcp-networking` — Cloud NGFW / firewall policies・Secure Web Proxy・Cloud IDS・`gcloud network-security`。本スキルは Cloud Armor（エッジ防御）と VPC Service Controls（API 境界）
- `gcp-load-balancing` — ロードバランサー・backend services・クラシックの SSL 証明書・SSL policies。Certificate Manager の証明書を LB に付ける手順は LB 側の `lb-tls` と距離線で分け、Certificate Manager のリソースの扱いは本スキル
- `gcp-foundation` — IAM・サービスアカウント・Workload / Workforce Identity Federation・Privileged Access Manager のガイド・Organization Policy・Cloud Asset Inventory・Identity Platform の REST API（`identitytoolkit`）。本スキルは `gcloud pam` と PAM の IAM ロールの機械生成ページと Identity Platform のガイド
- `gcp-run` — Cloud Run・App Engine。IAP 配下で動かす場合の有効化手順は本スキルの `iap-overview-setup`
- `gcp-storage` / `gcp-databases-relational` / `gcp-databases-nosql` — 各サービス側の CMEK 設定。鍵そのものと Autokey は本スキルの `kms-*`
- `gcp-cli` — gcloud 全般のインストール・設定・認証・出力フォーマット
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリの共通パターン
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `gcp-observability`— Cloud Logging・Cloud Audit Logs・Cloud Monitoring
- `gcp-devops` — Artifact Registry・Cloud Build・Cloud Deploy・`gcloud artifacts`（Artifact Analysis の `gcloud artifacts docker images scan` 等もこちら）
- `gcp-iac` — Terraform
- `gcp-sdp-fraud-defense` — Sensitive Data Protection（DLP）・reCAPTCHA（Google Cloud Fraud Defense）
- `gcp-messaging-workflows`— Pub/Sub
- `gcp-bigquery` — BigQuery
- `cloudflare-workers` — Cloudflare Workers の secrets は別物。Secret Manager は Google Cloud のシークレット管理
- `vercel` — Vercel の環境変数は別物。Secret Manager は Google Cloud のシークレット管理
- `supabase` / `better-auth` — Supabase Auth・Better Auth は別物。Identity Platform は Google Cloud の CIAM
- `docker` — イメージのビルド。本スキルはビルド後のスキャン・署名・デプロイ時検証（Artifact Analysis・Binary Authorization）

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金（取得していない）。各プロダクトの公式の料金ページで確認する
- 単独で 2,570 行を超える大型ページ: `kms/docs/kms-regulatory-compliance`（コントロールパッケージ別の KMS 対応。Assured Workloads と重なる）・`vpc-service-controls/docs/supported-products`（対応プロダクトと制限の一覧）・`kms/docs/create-key`（言語別の鍵作成手順）・`secret-manager/parameter-manager/docs/cmek`
- 予算で外した主なページ: Cloud HSM のクイックスタート（`kms/docs/hsm`）・事前構成 WAF ルールの一覧（`armor/docs/waf-rules`）・非対称鍵による署名の作成と検証（`kms/docs/create-validate-signatures`）・RSA 鍵による暗号化と復号（`kms/docs/encrypt-decrypt-rsa`）・パラメータからのシークレット参照（`parameter-manager/docs/reference-secrets-in-parameter`）
- 収録しなかったガイド群: KMS の鍵バージョン管理・非対称鍵の操作・ラベル・監査ログ・組織ポリシー、Secret Manager の regional secrets の個別手順（global 版と同じ手順のため概要と比較のみ）、Parameter Manager のバージョン・CMEK・リージョンパラメータ、Binary Authorization のポリシー作成・attestor・GKE / Cloud Run / Distributed Cloud の個別手順、VPC Service Controls の個別サービスの制限、Certificate Manager の個別デプロイ手順と発行構成・2nd gen の個別手順、CA Service の従属 CA・証明書テンプレート・CRL、Identity Platform の各ログイン方法・SAML・MFA と Web / iOS / Android の手順、Cloud Armor の WAF ルール一覧・ログ・CDN 連携、Access Context Manager・IAP・Chrome Enterprise Premium の個別手順
- EKM パートナー向けの資料（`kms/docs/ekm-partner/**`。取得不可）・Binary Authorization の `platform-policies/**`（取得不可）
- Firebase Authentication（Identity Platform との比較は `identity-platform` に 1 ページあるが、Firebase 側は対象外）
- Security Command Center・Assured Workloads 等（`gcp-security-compliance`）、Cloud NGFW・Secure Web Proxy・Cloud IDS（`gcp-networking`）、Cloud Logging・監査ログ（`gcp-observability`）、Sensitive Data Protection・reCAPTCHA（`gcp-sdp-fraud-defense`）
- Java / Go / C# / PHP / C++ / Ruby の SDK

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-18（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14（機械生成分）、gcloud 593.0.0
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 の help / IAM roles-permissions reference / `google-api-python-client` 同梱の Discovery document（`main` 時点、commit SHA は未記録））。他の 22 カテゴリは公式ガイド由来の手書き
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS のみ。`fault-testing` は README 上 alpha コマンドのみ
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に理由を残す
- 取得後に公式ページの URL が移動したものがある。証明書ベースのアクセス（CBA）のページは内容が Chrome Enterprise Premium だが、現行の公式 URL は `access-context-manager/docs/` 配下（`chrome-enterprise-premium/` カテゴリに収録）。ページの `source:` と Notes は現行 URL を指す
- 非推奨・廃止（references で確認したもの）:
  - Web Risk Submission API は機能凍結・新規受付終了、遅くとも December 31, 2027 に廃止（`web-risk/submission-api.md`）
  - Binary Authorization の legacy continuous validation（CV）は April 15, 2024 から新規プロジェクトで有効化不可、May 1, 2025 に既存プロジェクトの Pod 監視を停止（`binary-authorization/deprecation-cv-project-singleton-policy.md`）。後継はチェックベースのプラットフォームポリシーによる CV（Preview。`binary-authorization/overview-cv.md`）
  - Cloud Armor の named IP address lists は非推奨で Google Threat Intelligence feeds を推奨（`cloud-armor-waf-ddos-bots/threat-intelligence.md`）。`evaluatePreconfiguredExpr()` は非推奨で `evaluatePreconfiguredWaf()` を推奨（`cloud-armor-security-policies/rules-language-reference.md`）。gcloud の `--action=redirect-to-recaptcha` も非推奨（`cloud-armor-waf-ddos-bots/bot-management.md`）
  - Compute Engine の CSEK は非推奨（`kms-concepts/key-management-service.md`）
  - CMEK 対応サービス一覧の Vertex AI Workbench managed / user-managed notebooks は Deprecated 表記（`kms-cmek-autokey/compatible-services.md`）
  - Certificate Manager の第 1 世代 API は非推奨ではない（`certificate-manager/v2-overview.md`）
- Assured Open Source Software には 2 系統ある。本スキルの `software-supply-chain` は `assured-open-source-software/` 配下のガイドで、Security Command Center Premium 版（`security-command-center/docs/aoss-*`）は `gcp-security-compliance` 側
- Public CA は Certificate Manager 経由のガイド（`certificate-manager/public-ca.md`）と `gcloud publicca` の機械生成ページで扱う
- 旧名: BeyondCorp Enterprise は Chrome Enterprise Premium に改称（gcloud グループと IAM サービスは `beyondcorp` のまま）、Container Analysis は Artifact Analysis に改称（API と IAM サービスは `containeranalysis` のまま）
- 新しいフラグ・機能は `gcloud help` と公式 reference で確認する
