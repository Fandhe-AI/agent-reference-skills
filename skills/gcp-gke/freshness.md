# gcp-gke: 鮮度・ライセンス・既知の制約

SKILL.md から分けた節。

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-16（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin）、2026-12-24（ガイドの一部。取得し直した出典と範囲は各ページの Source 行か Notes に記載）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分）、gcloud 593.0.0 / 596.0.1
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0 と v2.204.1、IAM の取得日 2026-11-14 と 2026-12-23 の表記が混在する
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM reference / Discovery）。他の 20 カテゴリは公式ガイド由来の手書き
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（EXAMPLES を足したページもある）。gcloud 593.0.0 でのパース検査のため、help の例の一部は訂正・補完してある（各ページの Notes を参照）
- 非推奨・サポート終了（日付は references の記載どおり）:
  - Policy Controller — 2026-11-12 に非推奨、サポート終了は 2027-12-31。2027-01-31 以降は、まだ有効にしていない fleet host project で新規に有効化できない（有効化済みのプロジェクトは、新規・既存のメンバークラスターで引き続き有効化・利用できる。GKE は 1.38 以前）。GKE 1.39 以降は非対応（`config-sync-policy/policy-controller-deprecation.md`）
  - GKE on AWS / GKE on Azure — サポート終了は 2027-03-17（`gke-multicloud/aws-deprecation-announcement.md` / `azure-deprecation-announcement.md`）。GKE attached clusters は非推奨ではない
  - Identity Service for GKE（Google Cloud 上の GKE クラスター）— 2026-07-01 に非推奨、1.37 以降は非対応（`fleet-management/identity-service-deprecation.md`）。Connect gateway と Google Distributed Cloud の GKE Identity Service は非推奨ではない
  - `gcloud container hub` は `gcloud container fleet` の旧称
  - Anthos の名称は GKE Enterprise / fleet / Google Distributed Cloud などへ移行済み（Anthos Service Mesh と Traffic Director は 2024-05-23 に Cloud Service Mesh へ統合）
- Knative serving は GKE Enterprise の fleet 前提のインストール手順（`knative-install-on-gcp.md`）。既存の非 fleet インストールを上書きするため、公式の警告に従う
- GKE のバージョン依存の機能は版・リージョン・モードで可用性が異なる。各ページの前提を確認してから当てはめる
- GKE は頻繁に更新される。新しいバージョンのフラグ・機能は `gcloud help` と公式 reference で確認する
