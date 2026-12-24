---
name: gcp-security-compliance
description: >
  Google Cloud (GCP) の Security Command Center (SCC)・Security posture・Model Armor・Assured Workloads・Access Approval/Transparency・Key Access Justifications (KAJ)・Standard/Premium/Enterprise・findings・Event/Container/VM Threat Detection・Security Health Analytics・Web Security Scanner・AI Protection・CIEM・DSPM・Risk Manager・Audit/Compliance Manager・Sovereign Controls by Partners。KMS/IAP は gcp-security
user-invocable: false
---

# gcp-security-compliance

Google Cloud (GCP) のセキュリティ態勢・脅威検出・コンプライアンス系スキル。Security Command Center（SCC。Standard / Premium / Enterprise（非推奨）のサービスティア・アクティベーション・アクセス制御・データ所在地・検出結果のクラス / 重大度 / 状態 / ミュート / セキュリティマーク・API / 通知 / エクスポート・Event Threat Detection / VM Threat Detection / Cloud Run Threat Detection / Agent Platform Threat Detection・Security Health Analytics・脆弱性評価・Web Security Scanner・攻撃の発生可能性（attack exposure）と有害な組み合わせ（toxic combinations））、Security posture と IaC 検証、AI Protection・CIEM・DSPM（非推奨）・Risk Manager、Compliance Manager（フレームワーク・Cloud Controls・CEL）、Model Armor（テンプレート・フィルタ・統合・ロギング）、Assured Workloads（フレームワーク・コントロールパッケージ・Cloud Controls・EU Data Boundary・IL4）、Access Approval・Access Transparency・Key Access Justifications（KAJ）、Audit Manager、Sovereign Controls by Partners を扱う。加えて gcloud 8 グループ・REST（Discovery）7 API・IAM ロールを収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。SCC の機械生成ページと手書きガイドは SCC のティア表記（Standard-legacy / Standard / Premium / Enterprise（Deprecated））を原文どおりに残す。

**鍵・シークレット・証明書・アクセス境界（Cloud KMS・Cloud HSM・Cloud EKM・CMEK・Autokey・Secret Manager・Parameter Manager・Certificate Manager・Certificate Authority Service・IAP・VPC Service Controls・Access Context Manager・Cloud Armor・Binary Authorization・Artifact Analysis・Identity Platform・Web Risk）は `gcp-security`**。Key Access Justifications のガイドは本スキル、`gcloud kms` と KAJ ポリシーの REST（`cloudkms`）は `gcp-security`。

## 補助ファイル（SKILL.md から分けた節）

次のファイルは SKILL.md から分けた節で、原文のまま置いている。読む条件に当てはまるときだけ開く。

| 読む条件 | ファイル |
| --- | --- |
| `references/` 配下の全カテゴリの配置、各カテゴリの担当範囲、gcloud グループ・REST API・IAM サービスの一覧を確認するとき | [layout.md](layout.md) |
| 「収録していない」と答える前に、対象外を確認するとき | [coverage.md](coverage.md) |
| 取得日・gcloud の版・ライセンス・非推奨 / サポート終了の日付・既知の制約を確認するとき | [freshness.md](freshness.md) |

## ディレクトリ構成

カテゴリ単位の短い一覧。各 `references/<カテゴリ>/README.md` が索引。下位ディレクトリ・ページ名・gcloud グループ・REST API・IAM サービスの全一覧は [layout.md](layout.md) を読む。

```text
skills/gcp-security-compliance/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-12-01）/ 596.0.1（取得 2026-12-23）
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
    scc-overview-tiers/
    scc-findings/
    scc-api-notifications-export/
    scc-threat-detection/
    scc-vulnerabilities-sha/
    scc-web-security-scanner/
    scc-security-posture-iac/
    scc-attack-exposure/
    ai-protection-ciem-dspm-risk-manager/
    compliance-manager/
    model-armor/
    model-armor-templates/
    assured-workloads/
    assured-workloads-cloud-controls/
    access-approval-transparency-kaj/
    audit-manager/
    sovereign-controls-by-partners/
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/README.md` からグループの README（例: `references/gcloud/scc/README.md`）→ グループページ・コマンドページを引く。`gcloud kms`（KAJ ポリシー含む）は `gcp-security`、`gcloud compute`（Shielded VM・Confidential Computing 等）は `gcp-compute`、`gcloud container binauthz` は `gcp-gke`
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は `accessapproval` / `assuredworkloads` / `auditmanager` / `cloudcontrolspartner` / `securitycenter` / `securityposture` / `websecurityscanner`
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く。`securitycenter` は `securitycenter-1.md`〜`securitycenter-4.md`、`cloudsecuritycompliance` は `-1` / `-2` に分割されているため、ロール ID（例: `roles/securitycenter.adminEditor`）で `references/iam/` 配下を grep して該当ファイルを特定する
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. 鍵・シークレット・証明書・IAP・VPC Service Controls・Cloud Armor は `gcp-security`。IAM の基盤・Organization Policy・Privileged Access Manager は `gcp-foundation`
6. 廃止・縮退を確認するときは `scc-overview-tiers/deprecations.md`（SCC の廃止表）、`scc-overview-tiers/service-tiers.md`（Enterprise ティア）、`ai-protection-ciem-dspm-risk-manager/dspm-data-security.md`（DSPM）を引く

`samples/` と `scripts/` は本スキルに無い。コマンドは `references/gcloud/` を引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| gcloud のコマンド・フラグを調べたい（8 グループ） | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `gcloud scc`（findings・muteconfigs・notifications・bqexports・sources・postures・posture-deployments・iac-validation-reports・manage services / custom-modules）のフラグを調べたい | gcloud/scc | [references/gcloud/scc/README.md](references/gcloud/scc/README.md) |
| `gcloud assured`（workloads の create / update / violations・operations）のフラグを調べたい | gcloud/assured | [references/gcloud/assured/README.md](references/gcloud/assured/README.md) |
| `gcloud access-approval`（requests・settings・service-account）のフラグを調べたい | gcloud/access-approval | [references/gcloud/access-approval/README.md](references/gcloud/access-approval/README.md) |
| `gcloud audit-manager`（audit-reports・audit-schedules・audit-scopes・enrollments）のフラグを調べたい | gcloud/audit-manager | [references/gcloud/audit-manager/README.md](references/gcloud/audit-manager/README.md) |
| `gcloud compliance-manager`（cloud-controls・frameworks・framework-deployments）のフラグを調べたい | gcloud/compliance-manager | [references/gcloud/compliance-manager/README.md](references/gcloud/compliance-manager/README.md) |
| `gcloud model-armor`（templates・floorsettings）のフラグを調べたい | gcloud/model-armor | [references/gcloud/model-armor/README.md](references/gcloud/model-armor/README.md) |
| `gcloud web-security-scanner`（alpha: scan-configs・scan-runs）を調べたい | gcloud/web-security-scanner | [references/gcloud/web-security-scanner/README.md](references/gcloud/web-security-scanner/README.md) |
| `gcloud workspace-key-access`（beta: configs・endpoints・operations）を調べたい | gcloud/workspace-key-access | [references/gcloud/workspace-key-access/README.md](references/gcloud/workspace-key-access/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/securitycenter.*` / `roles/modelarmor.*` / `roles/accessapproval.*` / `roles/cloudsecuritycompliance.*` / `roles/auditmanager.*` / `roles/cloudsecurityscanner.*` 等） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| 各 API のメソッド | rest/accessapproval、rest/assuredworkloads、rest/auditmanager、rest/cloudcontrolspartner、rest/securitycenter、rest/securityposture、rest/websecurityscanner | [references/rest/accessapproval/README.md](references/rest/accessapproval/README.md)、[references/rest/assuredworkloads/README.md](references/rest/assuredworkloads/README.md)、[references/rest/auditmanager/README.md](references/rest/auditmanager/README.md)、[references/rest/cloudcontrolspartner/README.md](references/rest/cloudcontrolspartner/README.md)、[references/rest/securitycenter/README.md](references/rest/securitycenter/README.md)、[references/rest/securityposture/README.md](references/rest/securityposture/README.md)、[references/rest/websecurityscanner/README.md](references/rest/websecurityscanner/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型 | rest-schemas/accessapproval、rest-schemas/assuredworkloads、rest-schemas/auditmanager、rest-schemas/cloudcontrolspartner、rest-schemas/securitycenter、rest-schemas/securityposture、rest-schemas/websecurityscanner | [references/rest-schemas/accessapproval/README.md](references/rest-schemas/accessapproval/README.md)、[references/rest-schemas/assuredworkloads/README.md](references/rest-schemas/assuredworkloads/README.md)、[references/rest-schemas/auditmanager/README.md](references/rest-schemas/auditmanager/README.md)、[references/rest-schemas/cloudcontrolspartner/README.md](references/rest-schemas/cloudcontrolspartner/README.md)、[references/rest-schemas/securitycenter/README.md](references/rest-schemas/securitycenter/README.md)、[references/rest-schemas/securityposture/README.md](references/rest-schemas/securityposture/README.md)、[references/rest-schemas/websecurityscanner/README.md](references/rest-schemas/websecurityscanner/README.md) |
| SCC の概要・サービスティア（Standard / Premium / Enterprise）・アクティベーション・アクセス制御・データ所在地・廃止告知を知りたい | scc-overview-tiers | [references/scc-overview-tiers/README.md](references/scc-overview-tiers/README.md) |
| 検出結果のクラス・重大度・状態・ライフサイクル・ミュート・クエリ・セキュリティマーク、外部公開の検出（External Exposure）の有効化と設定を調べたい | scc-findings | [references/scc-findings/README.md](references/scc-findings/README.md) |
| API で検出結果を一覧したい・Pub/Sub 通知・BigQuery 等へのエクスポートを設定したい | scc-api-notifications-export | [references/scc-api-notifications-export/README.md](references/scc-api-notifications-export/README.md) |
| Event Threat Detection・VM Threat Detection・Cloud Run / Agent Platform Threat Detection・相関する脅威・脅威を調査したい | scc-threat-detection | [references/scc-threat-detection/README.md](references/scc-threat-detection/README.md) |
| Security Health Analytics・カスタムモジュール・ソフトウェア脆弱性の評価を調べたい | scc-vulnerabilities-sha | [references/scc-vulnerabilities-sha/README.md](references/scc-vulnerabilities-sha/README.md) |
| Web Security Scanner の概要・使い方・カスタムスキャン・検出結果の修正を知りたい | scc-web-security-scanner | [references/scc-web-security-scanner/README.md](references/scc-web-security-scanner/README.md) |
| Security posture・secure-by-default テンプレート・IaC 検証（対応アセットとポリシー）を知りたい | scc-security-posture-iac | [references/scc-security-posture-iac/README.md](references/scc-security-posture-iac/README.md) |
| 攻撃の発生可能性（attack exposure）・高価値リソースセット・有害な組み合わせ・リスクレポートを知りたい | scc-attack-exposure | [references/scc-attack-exposure/README.md](references/scc-attack-exposure/README.md) |
| AI Protection・CIEM・DSPM（非推奨）・Risk Manager（Cyber Insurance Hub）を知りたい | ai-protection-ciem-dspm-risk-manager | [references/ai-protection-ciem-dspm-risk-manager/README.md](references/ai-protection-ciem-dspm-risk-manager/README.md) |
| Compliance Manager の有効化・フレームワークの適用と監視・監査・CEL 式を知りたい | compliance-manager | [references/compliance-manager/README.md](references/compliance-manager/README.md) |
| Model Armor の概要・統合（Vertex AI 等）・フィルタのバージョン・ロギング・ベストプラクティスを知りたい | model-armor | [references/model-armor/README.md](references/model-armor/README.md) |
| Model Armor のテンプレート管理・リトライ戦略を知りたい | model-armor-templates | [references/model-armor-templates/README.md](references/model-armor-templates/README.md) |
| Assured Workloads の概要・主要概念・責任共有・フレームワーク・コントロールパッケージ・鍵管理・移行・EU Data Boundary を知りたい | assured-workloads | [references/assured-workloads/README.md](references/assured-workloads/README.md) |
| フレームワークと Cloud Controls の管理・ルールの記述・エンドポイント / TLS 暗号スイートの制限・IL4 を知りたい | assured-workloads-cloud-controls | [references/assured-workloads-cloud-controls/README.md](references/assured-workloads-cloud-controls/README.md) |
| Access Approval・Access Transparency・Key Access Justifications（KAJ）の概要・構成・既定ポリシー・ログを知りたい | access-approval-transparency-kaj | [references/access-approval-transparency-kaj/README.md](references/access-approval-transparency-kaj/README.md) |
| Audit Manager の有効化・リソースの登録・監査の実行・フレームワークの作成を知りたい | audit-manager | [references/audit-manager/README.md](references/audit-manager/README.md) |
| Sovereign Controls by Partners のフォルダ・鍵管理・対応プロダクト・データ境界（ドイツ T-Systems / フランス S3NS）を知りたい | sovereign-controls-by-partners | [references/sovereign-controls-by-partners/README.md](references/sovereign-controls-by-partners/README.md) |

## 他スキルとの使い分け

- `gcp-security` — Cloud KMS（Cloud HSM・Cloud EKM・鍵のインポート・Autokey・CMEK）・Secret Manager・Parameter Manager・Certificate Manager・Certificate Authority Service・Public CA・IAP（TCP 転送を含む）・Chrome Enterprise Premium / BeyondCorp・Access Context Manager・VPC Service Controls・Cloud Armor のガイド・Binary Authorization・Artifact Analysis・Software Supply Chain Security・Assured OSS・Identity Platform・Web Risk。本スキルは SCC とその検出サービス・Security posture・Model Armor・Assured Workloads・Access Approval / Access Transparency / Key Access Justifications（ガイド）・Audit Manager・Compliance Manager・Sovereign Controls by Partners。KAJ の `gcloud kms` と `cloudkms` REST は `gcp-security`
- `gcp-compute` — `gcloud compute security-policies` / `org-security-policies`（Cloud Armor）・`gcloud compute ssl-certificates`・IAP トンネル（`start-iap-tunnel`・`ssh --tunnel-through-iap`）・Compute REST と `roles/compute.*`・Shielded VM / Confidential Computing。SCC の VM Threat Detection の概念は本スキル
- `gcp-gke` — `gcloud container binauthz`・GKE のセキュリティ・クラスターでの Binary Authorization の強制。SCC の Container Threat Detection の概要は `gcp-gke` が担当し、本スキルの `scc-threat-detection` は Event / VM / Cloud Run / Agent Platform Threat Detection
- `gcp-networking` — Cloud NGFW・ファイアウォールポリシー・Secure Web Proxy・Cloud IDS・`gcloud network-security`
- `gcp-load-balancing` — ロードバランサー・backend services・クラシック SSL 証明書
- `gcp-foundation` — IAM・サービスアカウント・Workload / Workforce Identity Federation・Privileged Access Manager のガイド・Organization Policy・Cloud Asset Inventory・Identity Platform REST API（`identitytoolkit`）。SCC のロール付与の一般論と Organization Policy は本スキルではなく `gcp-foundation`
- `gcp-run` — Cloud Run / App Engine（IAP の背後に置く構成を含む）。SCC の Cloud Run Threat Detection の概念は本スキル
- `gcp-storage` / `gcp-databases-relational` / `gcp-databases-nosql` — サービス側から見た CMEK。Assured Workloads の鍵管理（`assured-workloads/key-management.md`）は本スキル
- `gcp-cli` — gcloud 全般のインストール・設定・認証・出力フォーマット。本スキルの 8 グループのコマンドは本スキル
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリの共通パターン。SCC・Model Armor 等の REST は本スキル
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `gcp-observability`— Cloud Logging・Cloud Audit Logs・Cloud Monitoring。Access Transparency のログの読み方と Model Armor のロギング設定は本スキル
- `gcp-devops` — Artifact Registry・Cloud Build・Cloud Deploy・`gcloud artifacts`
- `gcp-iac` — Terraform。IaC 検証（SCC の `validate-iac`）は本スキル
- `gcp-sdp-fraud-defense` — Sensitive Data Protection（DLP）・reCAPTCHA（Google Cloud Fraud Defense）
- `gcp-messaging-workflows`— Pub/Sub。SCC の通知とエクスポート設定は本スキル
- `gcp-bigquery` — BigQuery。SCC のエクスポート先の設定は本スキル
- 非 GCP との距離: Model Armor は Google Cloud のサービスとしてプロンプト・応答をスクリーニングする。`openai-agents` の guardrails や `anthropic-prompt-eval` の Claude 向けガードレールのガイダンスとは別
