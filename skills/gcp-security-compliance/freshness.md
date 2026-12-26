# gcp-security-compliance: 鮮度・ライセンス・既知の制約

SKILL.md から分けた節。原文のまま置いている。

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-18（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-12-24（ガイドの一部。取得し直した出典は各ページの Source 行に記載）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分: gcloud 593.0.0 / 596.0.1 の help・IAM roles-permissions reference・Discovery document）
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、次の版が混在する
  - gcloud: 596.0.1 は `assured workloads` の `create` / `update`、`audit-manager` の全ページ、`compliance-manager frameworks`、`model-armor` の全ページ、`workspace-key-access configs`。ほかは 593.0.0
  - Discovery: google-api-python-client v2.204.1 は `assuredworkloads` / `auditmanager` / `securitycenter`、v2.202.0 は `accessapproval` / `cloudcontrolspartner` / `securityposture` / `websecurityscanner`
  - IAM: 取得日 2026-12-23 は `accessapproval` / `assuredworkloads` / `auditmanager` / `axt` / `cloudsecuritycompliance` / `cloudsecurityscanner` / `externalexposure` / `modelarmor` / `riskmanager` / `securitycenter` / `threatintelligence` / `wiz` / `workspacekeyaccess`。ほかは 2026-11-14
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（Discovery は `google-api-python-client` 同梱の文書。タグと commit は各ページの Notes に記載）。他の 17 カテゴリは公式ガイド由来の手書き
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）。`web-security-scanner` は alpha のみ、`workspace-key-access` は beta のみ
- 公式の例の一部は安全性・正しさのため修正済み。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行があり、`## Notes` に理由がある
- 取得後に公式ページが移動したものがある（SCC 旧パスの Model Armor ページは `model-armor/` へ、Sovereign Controls の旧パスは `data-boundaries/` へ解決）。各ページは現行 URL を `source:` に記録している
- 非推奨・停止（日付は `scc-overview-tiers/deprecations.md` の原文どおり）:
  - SCC Enterprise サービスティア: 非推奨 May 21, 2026、停止 On or after May 21, 2027。該当組織は Premium へ自動で移行する（`scc-overview-tiers/service-tiers.md`・`deprecations.md`）
  - Data Security Posture Management（DSPM）: 非推奨 September 14, 2026、停止 On or after February 1, 2027。新規組織は利用不可（`ai-protection-ciem-dspm-risk-manager/dspm-data-security.md`・`scc-overview-tiers/deprecations.md`）
  - Artifact guard with CI/CD integration: 非推奨 September 30, 2026、停止 On or after October 30, 2026（`scc-overview-tiers/deprecations.md`。ページは未収録）
  - 過去の停止（Rapid Vulnerability Detection・SHA の手動の状態変更・SHA のセキュリティマークによる allowlist・Asset API と `gcloud scc assets`（`update-marks` を除く））は `scc-overview-tiers/deprecations.md` の表に残る
- Preview の機能（AWS の VM Threat Detection 等）は各ページが Preview と明記している。前提のティアと版を確認してから当てはめる
- SCC のティア・検出器・フレームワークは頻繁に更新され、検出器は事前の告知なく停止されうる（`deprecations.md`）。新しいフラグ・機能は `gcloud help` と公式 reference で確認する
