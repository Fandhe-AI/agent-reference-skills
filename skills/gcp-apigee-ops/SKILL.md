---
name: gcp-apigee-ops
description: >
  Google Cloud (GCP) の Apigee 運用。プロビジョニング (one-click・CLI・Terraform・CMEK・データレジデンシー)・インスタンス / Spaces / ユーザー・Apigee hybrid v1.17 (Helm インストール・overrides・Cassandra・WIF・ログ / メトリクス・アップグレード)・Apigee Operator for Kubernetes・Adapter for Envoy・PSC / VPC-SC・Debug (旧 Trace)・Apigee Connect・トラブルシュート playbook。プロキシ開発・gcloud / REST は gcp-apigee
user-invocable: false
---

# gcp-apigee-ops

Google Cloud (GCP) の Apigee 運用側のスキル。収録範囲は次のとおり。

- プロビジョニング（Console の one-click / 手順型、gcloud 版、CLI 手順 Step 1〜9、Terraform の概要、CMEK、データレジデンシー、トラブルシュート）
- 管理（インスタンス、複数リージョン、メンテナンス、client IP 解決、ingress access ログ、Spaces、ユーザーとロール、IAM Conditions）
- セキュリティ・ネットワーク・IAM（IAM ベースのアクセス制御、Google 認証、暗号化キー、VPC Service Controls、データマスキング、PSC、Shared VPC、NAT IP、ターゲットへの TLS）
- Apigee hybrid v1.17（アーキテクチャ・対応プラットフォーム・前提条件、Helm インストール、overrides、環境・virtual host・ingress TLS、サービスアカウントと WIF、Vault・Kubernetes secrets、Cassandra の構成・スケール・バックアップ・復元、ログ / メトリクス / Apigee Connect、アップグレード・ロールバック・アンインストール）
- Apigee Operator for Kubernetes（apim operator）と Apigee Adapter for Envoy（extension processor を含む）
- Debug（旧 Trace）・ヘルスチェック・antipatterns・Apigee の非推奨一覧
- トラブルシュート playbook

機械生成の層は IAM の `apigeeconnect`（Apigee Connect の 3 ロール）のみ。gcloud グループ・REST API は持たない。それらは `gcp-apigee` が担当する。

参照本文は英語（公式ドキュメントの原語）。

## 重要な注意

- **hybrid の版**: 手書きページは hybrid v1.17 を基準とする（アップグレード手順は 1.17.9、`supported-platforms.md` は 1.15〜1.17 の互換表）。Apigee Operator for Kubernetes の Helm chart は 1.1.2。版が URL に無いページ（`supported-platforms.md` 等）は表の列が hybrid のマイナー版
- **hybrid のインストールは Helm**: `apigeectl` は hybrid 1.12 以降で非推奨。`apigeectl` の記述はほぼ hybrid v1.11 の docs にしか無い
- **Apigee Connect**: 管理プレーンと MART の接続。hybrid 側は `apigee-hybrid-logging-metrics/apigee-connect.md` と `apigee-hybrid-identity-secrets/mart-service-account.md`、IAM は `references/iam/apigeeconnect.md`
- IAM ページの `roles/apigeeconnect.viewer` の権限に `resourcemanager.projects.*` が含まれる点などは `references/iam/apigeeconnect.md` の説明を参照する。権限表に無い権限は「付与されていない」証拠にならない

## 非推奨・終了（原文のまま、範囲を限る）

出典は `data/lifecycle.json` の `apigee`（取得 2026-11-30）と、該当ページの Notes。いずれも機能単位で、Apigee・Apigee hybrid 自体は継続する。

- **Apigee Classic UI**: 非推奨一覧の行は「May 29, 2025 | August 29, 2025」。Apigee release notes の 2025-11-02 の項に「The Apigee Classic UI shutdown is complete.」とあり、非推奨一覧は終了日が取得日より前でも行を残している（`apigee-debug-trace-antipatterns/deprecations.md`）
- **`apigeectl`**: 非推奨一覧は 2024-04-17 に非推奨・2025-04-17 に終了。hybrid v1.17 の CLI reference は「deprecated in Apigee hybrid version 1.12 and later. Use Helm」、`helm-reference` は「has not been supported since Apigee hybrid v1.11」と書き、原文の食い違いは両方残している（`apigee-hybrid-install-config/cli-reference.md`）
- **hybrid の旧版**: 公式の EOL 日は 1.14 以前で到達済み。月次パッチは出ず、明示的な例外契約の顧客以外はアップグレードが必要（`apigee-hybrid-overview-install/supported-platforms.md`）
- 非推奨一覧にはほかに ProxyV2 / TargetV2 metrics・Configurable API proxies (Preview)・Gemini Code Assist の `@Apigee` ツール・GenAI Incident Summary (Preview) がある（`data/lifecycle.json` の `scope`）
- **`apigeeconnect`**: 告知なし。release notes は Apigee Connect agent が修正を受け続けていることを示すのみ（`data/lifecycle.json`、弱い根拠）

## ディレクトリ構成

```text
skills/gcp-apigee-ops/
  SKILL.md
  references/
    iam/                             # 機械生成: IAM roles-permissions（apigeeconnect の 1 ファイル）
      README.md
      apigeeconnect.md
    apigee-provisioning/             # 12 ページ
    apigee-provisioning-cli/         # 8 ページ
    apigee-admin-instances-users/    # 8 ページ
    apigee-security-networking-iam/  # 10 ページ
    apigee-hybrid-overview-install/  # 9 ページ
    apigee-hybrid-install-overrides/ # 1 ページ
    apigee-hybrid-install-helm-charts/ # 8 ページ
    apigee-hybrid-install-config/    # 16 ページ
    apigee-hybrid-cassandra/         # 11 ページ
    apigee-hybrid-identity-secrets/  # 8 ページ
    apigee-hybrid-operations/        # 10 ページ
    apigee-hybrid-logging-metrics/   # 13 ページ
    apigee-apim-operator-kubernetes/ # 10 ページ
    apigee-envoy-adapter/            # 7 ページ
    apigee-debug-trace-antipatterns/ # 12 ページ
    apigee-troubleshoot-playbooks/   # 9 ページ
```

手書きの 16 カテゴリが合計 152 ページ（各カテゴリに README.md あり）。各カテゴリ直下の `README.md` は索引表。`gcloud/` `rest/` `rest-schemas/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. hybrid の作業は流れ順に引く: 概要・前提（`apigee-hybrid-overview-install`）→ overrides（`apigee-hybrid-install-overrides`）→ Helm の手順（`apigee-hybrid-install-helm-charts`）→ 環境・TLS・サービスアカウント（`apigee-hybrid-install-config`）→ 運用（`apigee-hybrid-operations` / `apigee-hybrid-cassandra` / `apigee-hybrid-logging-metrics`）
3. IAM ロール・権限（Apigee Connect）→ `references/iam/apigeeconnect.md`。Apigee 本体のロールは `apigee-admin-instances-users/apigee-roles-and-iam-conditions.md`
4. gcloud コマンド・REST のメソッド → 本スキルには無い。`gcp-apigee` を引く
5. エラーや障害 → `apigee-troubleshoot-playbooks`、デバッグ → `apigee-debug-trace-antipatterns`

`samples/` と `scripts/` は本スキルに無い。コードは各ガイドのコードブロックを引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Apigee Connect の IAM ロール・権限を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| one-click プロビジョニング・Console の手順・CMEK・データレジデンシー・Terraform・gcloud の使い始め・内部 proxy の呼び出し | apigee-provisioning | [references/apigee-provisioning/README.md](references/apigee-provisioning/README.md) |
| CLI による Apigee のプロビジョニング（環境変数・API 有効化・peering・組織・インスタンス・環境グループ・MIG / PSC ルーティング・サンプル proxy） | apigee-provisioning-cli | [references/apigee-provisioning-cli/README.md](references/apigee-provisioning-cli/README.md) |
| インスタンス・複数リージョン・メンテナンス・client IP・ingress access ログ・Spaces・ユーザー / ロール・IAM Conditions | apigee-admin-instances-users | [references/apigee-admin-instances-users/README.md](references/apigee-admin-instances-users/README.md) |
| IAM 制御・Google 認証・CMEK・VPC Service Controls・データマスキング・PSC・Shared VPC・NAT IP・TLS | apigee-security-networking-iam | [references/apigee-security-networking-iam/README.md](references/apigee-security-networking-iam/README.md) |
| hybrid のアーキテクチャ・対応プラットフォーム・前提条件・クラスタ作成・namespace・cert-manager・CRD | apigee-hybrid-overview-install | [references/apigee-hybrid-overview-install/README.md](references/apigee-hybrid-overview-install/README.md) |
| hybrid の overrides ファイル（認証方式別テンプレート） | apigee-hybrid-install-overrides | [references/apigee-hybrid-install-overrides/README.md](references/apigee-hybrid-install-overrides/README.md) |
| hybrid の Helm インストール手順・WIF（GKE / 他プラットフォーム）での chart 設定 | apigee-hybrid-install-helm-charts | [references/apigee-hybrid-install-helm-charts/README.md](references/apigee-hybrid-install-helm-charts/README.md) |
| hybrid の TLS 証明書・ingress 公開・テスト proxy・サービスアカウント・環境・virtual host・ports・Helm chart 一覧・`apigeectl` 非推奨 | apigee-hybrid-install-config | [references/apigee-hybrid-install-config/README.md](references/apigee-hybrid-install-config/README.md) |
| Cassandra の StorageClass・本番設定・スケール・認証・バックアップ・復元・外部 datastore | apigee-hybrid-cassandra | [references/apigee-hybrid-cassandra/README.md](references/apigee-hybrid-cassandra/README.md) |
| hybrid の WIF・サービスアカウントキー・Vault・Kubernetes secrets・暗号化キー・Synchronizer のアクセス・MART サービスアカウント | apigee-hybrid-identity-secrets | [references/apigee-hybrid-identity-secrets/README.md](references/apigee-hybrid-identity-secrets/README.md) |
| hybrid のアップグレード・ロールバック・スケール / autoscale・専用ノード・アンインストール・org / リージョンの撤去・PV 拡張・セキュリティパッチ | apigee-hybrid-operations | [references/apigee-hybrid-operations/README.md](references/apigee-hybrid-operations/README.md) |
| hybrid のログ・メトリクス・監視・ApigeeIssue・Apigee Connect・データの保存先・guardrails・ingress 管理・Kubernetes リソース | apigee-hybrid-logging-metrics | [references/apigee-hybrid-logging-metrics/README.md](references/apigee-hybrid-logging-metrics/README.md) |
| Apigee Operator for Kubernetes のインストール・ポリシー追加・API key / quota・トラブルシュート・アンインストール | apigee-apim-operator-kubernetes | [references/apigee-apim-operator-kubernetes/README.md](references/apigee-apim-operator-kubernetes/README.md) |
| Apigee Adapter for Envoy のインストール・運用・トラブルシュート・extension processor | apigee-envoy-adapter | [references/apigee-envoy-adapter/README.md](references/apigee-envoy-adapter/README.md) |
| Debug セッション・オフライン Debug・ヘルスチェック・antipatterns・Apigee の非推奨を調べたい | apigee-debug-trace-antipatterns | [references/apigee-debug-trace-antipatterns/README.md](references/apigee-debug-trace-antipatterns/README.md) |
| 504 / 503 のエラー・DNS 解決のタイムアウト・hybrid の API 呼び出し失敗・PSC ターゲットの接続・message processor | apigee-troubleshoot-playbooks | [references/apigee-troubleshoot-playbooks/README.md](references/apigee-troubleshoot-playbooks/README.md) |

## 他スキルとの使い分け

本スキルを含む 5 スキルの分割で担当を分ける。

- `gcp-apigee` — Apigee の開発側。gcloud・REST・API proxy・ポリシー等。本スキルは運用側で、機械生成は IAM `apigeeconnect` のみ
- `gcp-api-management` — API 管理の隣接製品（API Gateway・API hub 等）。Apigee 本体は対象外
- `gcp-hybrid-migration` — 移行系製品。Apigee hybrid の運用は本スキル
- `gcp-vmware-engine` — Google Cloud VMware Engine
- `gcp-networking` — VPC・Private Service Connect・Cloud NAT・Cloud DNS。本スキルは Apigee 側の設定のみ
- `gcp-load-balancing` — Cloud Load Balancing・NEG・Cloud CDN。Apigee の外部ルーティングで使う MIG の LB は各手順の範囲のみ
- `gcp-security` — Cloud KMS（CMEK）・VPC Service Controls・IAP・Cloud Armor
- `gcp-security-compliance` — Assured Workloads（データレジデンシーの手順で使う）
- `gcp-compute` — Compute Engine（MIG）
- `gcp-gke` — GKE・Fleet・Google Distributed Cloud。hybrid のクラスタ作成は各ページの範囲のみ
- `gcp-run` — Cloud Run・Cloud Tasks 等
- `gcp-devops` — Cloud Build・Artifact Registry（hybrid の Helm chart の取得元）
- `gcp-iac` — Terraform on Google Cloud・Infrastructure Manager。Apigee の Terraform の概要は `apigee-provisioning/terraform-overview.md`
- `gcp-databases-relational` — Cloud SQL・AlloyDB・Spanner（hybrid の Cassandra とは別）
- `gcp-observability` — Cloud Logging・Cloud Monitoring・Managed Service for Prometheus。hybrid のログ・メトリクスの設定は本スキル
- `gcp-architecture` — 設計ガイド
- `gcp-foundation` — IAM 全般・サービスアカウント・ADC
- `gcp-client-libraries` — クライアントライブラリ共通パターン
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 料金・クォータ・SLA・release notes
- Google Distributed Cloud air-gapped（`decisions.md` の方針。`gcp-gke` の software only と揃える）
- gcloud コマンド・REST リファレンス（`gcp-apigee`）
- 製品ごとの手順のうち、本スキルの 16 カテゴリに含まれないページ（hybrid の旧版 v1.16 以前の手順、`apigeectl` のコマンド参照を含む）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-12-26（hybrid 1.17.9 追従で変更したページ）・2026-12-23（それ以前の追従で変更したページ。各ページの `Source:` 行が正）、他の手書きガイドは 2026-11-30（`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いページは取得日で pin。hybrid は v1.17 の URL）、2026-11-14（IAM roles-permissions の `apigeeconnect`）
- gcloud・REST（Discovery document）の機械生成ページは `gcp-apigee` 側に収録し、本スキルには無い。gcloud の版はページごとに異なる。gcloud の版と Discovery document のタグは、`gcp-apigee` の各ページの Notes で確認する
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/iam/` は機械生成。他の 16 カテゴリは公式ガイド由来の手書き
- 公式ページ間の記述の食い違い（`apigeectl` の非推奨時期、Classic UI の終了日と取得日の前後関係）は本文を原文どおりに残し、各ページの `## Notes` に `Source inconsistency:` として記している
- 新しい hybrid の版・機能は公式ドキュメントで確認する
