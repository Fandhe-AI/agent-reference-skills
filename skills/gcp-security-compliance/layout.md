# gcp-security-compliance: ディレクトリ構成

SKILL.md から分けた節。原文のまま置いている。同じ階層の補助ファイル（layout.md・coverage.md・freshness.md）は、ツリーの先頭に載せている。

## ディレクトリ構成

```text
skills/gcp-security-compliance/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-12-01）/ 596.0.1（取得 2026-12-23）
      README.md
      access-approval/
        README.md                 # gcloud access-approval（requests・service-account・settings）
        access-approval-<group>.md
      assured/
        README.md                 # gcloud assured（operations・workloads create / delete / describe / enable-resource-monitoring / list / update / violations）
        assured-<group>.md
      audit-manager/
        README.md                 # gcloud audit-manager（audit-reports・audit-schedules・audit-scopes・enrollments・operations）
        audit-manager-<group>.md
      compliance-manager/
        README.md                 # gcloud compliance-manager（cloud-controls・cloud-control-deployments・frameworks・framework-deployments・operations）
        compliance-manager-<group>.md
      model-armor/
        README.md                 # gcloud model-armor（floorsettings・templates）
        model-armor-<group>.md
      scc/
        README.md                 # gcloud scc（findings・muteconfigs・notifications・sources・postures・posture-deployments・iac-validation-reports・manage services / custom-modules 等）
        scc-<group>.md
      web-security-scanner/
        README.md                 # gcloud web-security-scanner（scan-configs・scan-runs。alpha のみ）
        web-security-scanner-<group>.md
      workspace-key-access/
        README.md                 # gcloud workspace-key-access（configs・endpoints・operations。beta のみ）
        workspace-key-access-<group>.md
    iam/                          # 機械生成: IAM roles-permissions reference、取得 2026-11-14 / 2026-12-23
      README.md
      <service>.md                # accessapproval / assuredworkloads / auditmanager / axt（Access Transparency）/ ciem / cloudcontrolspartner / cloudsecuritycompliance-1・2 / cloudsecurityscanner（Web Security Scanner）/ dspm / modelarmor / riskmanager / securitycenter-1〜4 / securitycentermanagement / securityposture ほか
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # accessapproval / assuredworkloads / auditmanager / cloudcontrolspartner / securitycenter / securityposture / websecurityscanner
        <api>.md
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # rest/ と同じ 7 API
        <api>.md
    scc-overview-tiers/           # 公式ガイド由来（手書き）: SCC の概要・サービスティア・アクティベーション・アクセス制御・データ所在地・廃止告知
      README.md
      <page>.md                   # 例: service-tiers.md / deprecations.md
    scc-findings/                 # 検出結果のクラス・重大度・状態・ライフサイクル・確認と管理・ミュート・クエリ・セキュリティマーク・issues・外部公開の検出（External Exposure）
      README.md
      <page>.md
    scc-api-notifications-export/ # API による検出結果の一覧・通知（Pub/Sub）・エクスポート
      README.md
      <page>.md
    scc-threat-detection/         # 脅威の概要・Event Threat Detection・VM Threat Detection・Cloud Run / Agent Platform Threat Detection・相関する脅威・機密性の高い操作・調査
      README.md
      <page>.md
    scc-vulnerabilities-sha/      # Security Health Analytics・カスタムモジュール・ソフトウェア脆弱性の評価
      README.md
      <page>.md
    scc-web-security-scanner/     # Web Security Scanner の概要・使い方・カスタムスキャン・検出結果の修正
      README.md
      <page>.md
    scc-security-posture-iac/     # Security posture・secure-by-default テンプレート・IaC 検証
      README.md
      <page>.md
    scc-attack-exposure/          # 攻撃の発生可能性・高価値リソースセット・有害な組み合わせ・リスクレポート
      README.md
      <page>.md
    ai-protection-ciem-dspm-risk-manager/  # AI Protection・CIEM・DSPM（非推奨）・Risk Manager
      README.md
      <page>.md                   # 例: dspm-data-security.md
    compliance-manager/           # Compliance Manager: 有効化・フレームワークの適用と監視・監査・CEL 式
      README.md
      <page>.md
    model-armor/                  # Model Armor の概要・統合・フィルタのバージョン・ロギング・ベストプラクティス
      README.md
      <page>.md
    model-armor-templates/        # Model Armor のテンプレート管理・リトライ戦略
      README.md
      <page>.md
    assured-workloads/            # Assured Workloads の概要・主要概念・責任共有・フレームワーク・鍵・移行・EU Data Boundary
      README.md
      <page>.md
    assured-workloads-cloud-controls/  # フレームワーク / Cloud Controls の管理と監視・ルール・エンドポイント / TLS 暗号スイートの制限・IL4
      README.md
      <page>.md
    access-approval-transparency-kaj/  # Access Approval・Access Transparency・Key Access Justifications・管理アクセスの総覧
      README.md
      <page>.md
    audit-manager/                # Audit Manager: 有効化・リソースの登録・監査の実行と確認・フレームワーク・ロケーション
      README.md
      <page>.md
    sovereign-controls-by-partners/  # Sovereign Controls by Partners: フォルダ・鍵管理・責任共有・対応プロダクト・データ境界
      README.md
      <page>.md
```

`references/gcloud/` が担当する gcloud グループ（8）: `access-approval` / `assured` / `audit-manager` / `compliance-manager` / `model-armor` / `scc` / `web-security-scanner` / `workspace-key-access`。`web-security-scanner` は README 上 alpha コマンドのみ、`workspace-key-access` は README 上 beta コマンドのみ（configs / endpoints / operations の 3 グループ。本文は README の記載のみで、用途の説明は公式 reference で確認する）。`scc` は 221 コマンドで、`scc manage services` / `scc manage custom-modules`（検出サービスの有効化とカスタムモジュール）と `scc postures` 系（Security posture）を含む。GA コマンドのページは gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）（各ページ冒頭に明記）。

`references/rest/` `references/rest-schemas/` の API（7）: `accessapproval` / `assuredworkloads` / `auditmanager` / `cloudcontrolspartner`（Sovereign Controls by Partners 向けの Cloud Controls Partner API）/ `securitycenter` / `securityposture` / `websecurityscanner`（Discovery のみで gcloud は alpha）。Compliance Manager と Model Armor の API は同梱の Discovery document（`google-api-python-client`）に含まれないため REST ページを持たない（gcloud と IAM を引く）。

`references/iam/` のサービス: `accessapproval` / `assuredworkloads` / `auditmanager` / `axt`（Access Transparency）/ `ciem` / `cloudcontrolspartner` / `cloudnotifications` / `cloudsecuritycompliance`（Compliance Manager、2 分割）/ `cloudsecurityscanner`（Web Security Scanner）/ `compliancescanning` / `dspm` / `mandiant` / `modelarmor` / `riscconfigurationservice` / `riskmanager`（Cyber Insurance Hub）/ `securedlandingzone` / `securitycenter`（4 分割）/ `securitycentermanagement` / `securityposture` / `servicesecurityinsights` / `externalexposure` / `threatintelligence` / `wiz` / `workspacekeyaccess`。
