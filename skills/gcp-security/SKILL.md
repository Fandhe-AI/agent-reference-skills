---
name: gcp-security
description: >
  Google Cloud (GCP) の Cloud KMS・Secret Manager・Parameter Manager・Certificate Manager・CA Service (CAS)・IAP・VPC Service Controls・Access Context Manager・Cloud Armor・Cloud HSM・Cloud EKM・Autokey・CMEK・Public CA・Chrome Enterprise Premium (旧 BeyondCorp)・Binary Authorization・Artifact Analysis (旧 Container Analysis)・On-Demand Scanning・Assured OSS・Identity Platform・Web Risk。SCC 等は gcp-security-compliance。
user-invocable: false
---

# gcp-security

Google Cloud (GCP) のセキュリティ基盤スキル（鍵・秘密情報・証明書・アクセス境界・エッジ防御・ソフトウェアサプライチェーン）。Cloud KMS（鍵・key ring・保護レベル・Cloud HSM（Single-tenant / Bare Metal）・Cloud EKM・鍵のインポート・Autokey・CMEK）、Secret Manager（global / regional secrets・ローテーション・バックアップと復元（Preview））、Parameter Manager、Certificate Manager（Google マネージド証明書・trust config・Public CA・2nd gen）、Certificate Authority Service（CA プール・ルート CA・証明書リクエスト）、Public CA（`gcloud publicca`）を扱う。アクセス制御は Identity-Aware Proxy（IAP。有効化・署名付きヘッダー・TCP 転送・オンプレミス・外部 ID）、Chrome Enterprise Premium（旧 BeyondCorp Enterprise。証明書ベースのアクセス・Endpoint Verification）、Access Context Manager（アクセスレベル・アクセスポリシー）、VPC Service Controls（サービス境界・上り / 下りルール・ドライラン）、Cloud Armor（セキュリティポリシー・WAF・レート制限・Adaptive Protection・bot 管理・DDoS 対策）。サプライチェーンは Binary Authorization、Artifact Analysis（旧 Container Analysis。Container Scanning・On-Demand Scanning・SBOM・VEX）、Assured Open Source Software、Software Supply Chain Security。加えて Identity Platform（CIAM）と Web Risk のガイドと、gcloud 11 グループ・REST（Discovery）13 API・IAM ロール 16 サービスを収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。`pam`（Privileged Access Manager）と `fault-testing`（Fault Injection Testing）の gcloud は本スキルの機械生成ページのみで、ガイドは持たない（PAM のガイドは `gcp-foundation`）。

**Security Command Center（SCC）・Security posture・Web Security Scanner・Model Armor・Assured Workloads・Access Approval / Access Transparency・Key Access Justifications・Audit Manager・Compliance Manager・Sovereign Controls by Partners は姉妹スキル `gcp-security-compliance`**（`gcloud scc` / `assured` / `access-approval` / `audit-manager` / `compliance-manager` / `model-armor` / `web-security-scanner` / `workspace-key-access` もそちら）。

## ディレクトリ構成

```text
skills/gcp-security/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  task-map.md                     # タスク → カテゴリ マッピング（手書きガイド。SKILL.md から分離）
  references/
    gcloud/          # 機械生成: gcloud 593.0.0 / 596.0.1、取得 2026-11-14 / 2026-12-01 / 2026-12-23（11 グループ。グループごとの README・ページ）
    iam/             # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23（16 サービス）
    rest/            # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23（13 API）
    rest-schemas/    # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23（13 API）
    access-context-manager/
    artifact-analysis/
    binary-authorization/
    certificate-authority-service/
    certificate-manager/
    chrome-enterprise-premium/
    cloud-armor-security-policies/
    cloud-armor-waf-ddos-bots/
    iap-app-authentication/
    iap-overview-setup/
    iap-tcp-external-identities/
    identity-platform/
    kms-cmek-autokey/
    kms-concepts/
    kms-hsm-ekm-import/
    kms-key-operations/
    parameter-manager/
    secret-manager/
    software-supply-chain/
    vpc-service-controls-concepts/
    vpc-service-controls-perimeters/
    web-risk/
```

各カテゴリの下位ディレクトリ・gcloud グループ・REST API・IAM サービスの全一覧と、ページ名の型・注記は [layout.md](layout.md) を読む。カテゴリ配下のページ名を知りたいとき、gcloud グループや IAM サービスの対応を確かめたいときに引く。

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

手書きガイド（Cloud KMS・Secret Manager・Parameter Manager・Certificate Manager・CA Service・IAP・Chrome Enterprise Premium・Access Context Manager・VPC Service Controls・Cloud Armor・Binary Authorization・Artifact Analysis・Software Supply Chain・Identity Platform・Web Risk）の概念・手順のタスク対応行は [task-map.md](task-map.md) にある。概念・手順を探すときは先にそちらを読む。gcloud・IAM・REST の行は下表。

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
- 収録しなかったガイド群: KMS の鍵バージョン管理・非対称鍵の操作・ラベル・監査ログ・組織ポリシー、Secret Manager の regional secrets の個別手順（global 版と同じ手順のため概要と比較のみ。バックアップと復元は収録）、Parameter Manager のバージョン・CMEK・リージョンパラメータ、Binary Authorization のポリシー作成・attestor・GKE / Cloud Run / Distributed Cloud の個別手順、VPC Service Controls の個別サービスの制限、Certificate Manager の個別デプロイ手順と発行構成・2nd gen の個別手順、CA Service の従属 CA・証明書テンプレート・CRL、Identity Platform の各ログイン方法・SAML・MFA と Web / iOS / Android の手順、Cloud Armor の WAF ルール一覧・ログ・CDN 連携、Access Context Manager・IAP・Chrome Enterprise Premium の、各カテゴリの README に無い個別手順
- EKM パートナー向けの資料（`kms/docs/ekm-partner/**`。取得不可）・Binary Authorization の `platform-policies/**`（取得不可）
- Firebase Authentication（Identity Platform との比較は `identity-platform` に 1 ページあるが、Firebase 側は対象外）
- Security Command Center・Assured Workloads 等（`gcp-security-compliance`）、Cloud NGFW・Secure Web Proxy・Cloud IDS（`gcp-networking`）、Cloud Logging・監査ログ（`gcp-observability`）、Sensitive Data Protection・reCAPTCHA（`gcp-sdp-fraud-defense`）
- Java / Go / C# / PHP / C++ / Ruby の SDK

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-18（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-12-24（ガイドの一部: Secret Manager のバックアップと復元（ロケーションのページはその節だけ）、Access Context Manager の拡張セッション（アクセスバインディングのページはセッション長の注記だけ）、VPC Service Controls の対応 ID・上り / 下りルール・割り当て。各ページの Source 行か Notes に記載）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分）、gcloud 593.0.0 / 596.0.1
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM roles-permissions reference / `google-api-python-client` 同梱の Discovery document（v2.202.0、commit `ff24987` / v2.204.1、commit `e891d4c`））。他の 22 カテゴリは公式ガイド由来の手書き
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0 と v2.204.1、IAM の取得日 2026-11-14 と 2026-12-23 の表記が混在する
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- Secret Manager のバックアップと復元は Preview。`secret-manager/backup-and-restore.md` は REST で扱う（公式ガイドにはコンソールと REST の手順があり、gcloud の手順は無い）
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）。`fault-testing` は README 上 alpha コマンドのみ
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
