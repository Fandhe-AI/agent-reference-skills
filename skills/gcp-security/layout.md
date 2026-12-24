# gcp-security: ディレクトリ構成（全一覧）

SKILL.md から分けた。ディレクトリ構成の完全版。カテゴリごとのページ名の型と、gcloud グループ・REST API・IAM サービスの注記を含む。

```text
skills/gcp-security/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  task-map.md                     # タスク → カテゴリ マッピング（手書きガイド。SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0 / 596.0.1、取得 2026-11-14 / 2026-12-01 / 2026-12-23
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
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23
      README.md
      <service>.md                # accesscontextmanager / assuredoss / beyondcorp / binaryauthorization / certificatemanager / cloudkms / containeranalysis / containerscanning / iap / ondemandscanning / parametermanager / privateca / privilegedaccessmanager / publicca / secretmanager / faulttesting
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # accesscontextmanager / beyondcorp / binaryauthorization / certificatemanager / cloudkms / containeranalysis / iap / ondemandscanning / parametermanager / privateca / publicca / secretmanager / webrisk
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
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
    secret-manager/               # Secret Manager: 概要・ベストプラクティス・レプリケーション・ローテーション・regional secrets・バックアップと復元（Preview）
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
    access-context-manager/       # アクセスレベル・アクセスポリシー・スコープ付きポリシー・アクセスバインディング・Workforce Identity Federation の拡張セッション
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

`references/gcloud/` が担当する gcloud グループ（11）: `access-context-manager` / `beyondcorp` / `certificate-manager` / `fault-testing` / `iap` / `kms` / `pam` / `parametermanager` / `privateca` / `publicca` / `secrets`。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）（各ページ冒頭に明記）。`fault-testing` は README 上 alpha コマンドのみ。

`references/rest/` `references/rest-schemas/` の API（13）: `accesscontextmanager` / `beyondcorp` / `binaryauthorization` / `certificatemanager` / `cloudkms` / `containeranalysis` / `iap` / `ondemandscanning` / `parametermanager` / `privateca` / `publicca` / `secretmanager` / `webrisk`。

`references/iam/` のサービス（16）: `accesscontextmanager` / `assuredoss` / `beyondcorp`（Chrome Enterprise Premium）/ `binaryauthorization` / `certificatemanager` / `cloudkms` / `containeranalysis`（Artifact Analysis）/ `containerscanning` / `iap` / `ondemandscanning` / `parametermanager` / `privateca` / `privilegedaccessmanager` / `publicca` / `secretmanager` / `faulttesting`。
