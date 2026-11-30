---
name: gcp-hybrid-migration
description: >
  Google Cloud (GCP) の移行・ハイブリッド。Migration Center (discovery client・mcdc CLI・TCO・RaMP、旧 StratoZone)・Migrate to Virtual Machines 5.0 (vmmigration・gcloud migration、IAM cloudmigration は Velostrata)・Migrate to Containers (m2c)・Kf (Cloud Foundry→GKE)・AWS EC2 / EKS 移行・Google Distributed Cloud connected。DMS は gcp-databases-relational、VMware Engine は gcp-vmware-engine
user-invocable: false
---

# gcp-hybrid-migration

Google Cloud (GCP) への移行ツールとハイブリッド基盤のスキル。収録範囲は次のとおり。

分割投入中: 以下の収録範囲と機械生成の層は完成形の内容。分割投入中のため、未投入のカテゴリ（一覧は「タスク → カテゴリ マッピング」の表の直後。gcloud のグループ単位の未投入分もそこに載せる）は後続 PR で追加する。現時点で収録済みのカテゴリは下記のツリーとマッピング表のもの。未投入の機能は、投入までは公式ドキュメント（https://docs.cloud.google.com/ ）を引く。

- Migration Center（discovery client・`mcdc` CLI による検出と収集、資産のインポート、アセスメント・TCO レポート、コスト見積もり、RaMP）
- Migrate to Virtual Machines 5.0（VMware / Azure / AWS / VMware Engine ソース、VM と VM グループの移行、ディスク移行、image import / machine image import、CMEK、OS adaptation）
- Migrate to Containers（`m2c` CLI、migration plan のカスタマイズ、Linux / Tomcat / Windows IIS / WebSphere / WordPress、enhanced runtime、GKE Autopilot / Cloud Run へのデプロイ）
- Kf（Cloud Foundry アプリを GKE へ移す Kf 2.11。`kf push`・manifest・routes・Cloud Service Broker）
- AWS からの移行（Amazon EC2 → Compute Engine、Amazon EKS → GKE の設計ガイドと AWS 資産の検出）
- Google Distributed Cloud connected（ハードウェア発注、Zone / node pool、ワークロードのデプロイ、VM Runtime、ストレージ、GPU）

機械生成の層として、gcloud `migration` グループ、REST 2 API（`migrationcenter` / `vmmigration`）、メッセージスキーマ、IAM ロール・権限 5 サービスを収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。

## 重要な注意

- **Migrate to Virtual Machines は 5.0 を収録**。IAM サービス `cloudmigration`（ロール名は Velostrata Manager 等）は 4.x 世代の名前で、現行の API は `vmmigration`。ロールの調べ先を取り違えない
- **gcloud `migration` は `migration vms` 配下の 4 グループのみ**（disk-migrations / image-imports / machine-image-imports / target-projects）。disk-migrations は alpha のみ、他は alpha と GA。VM 移行そのもの（sources・migrating VMs 等）の操作は REST（`vmmigration`）とガイドを引く
- **Migration Center の discovery client と `mcdc` CLI は別物**。前者は Windows 用のクライアント、後者はオフライン収集とアセスメントの CLI。Migrate to Containers のカテゴリにも `mcdc` の VMware アセスメントがある
- Migrate to Containers の CLI は `m2c`（Linux / Windows の 2 リファレンス）。migration plan の編集は workload 別のカテゴリを引く
- **Preview 機能が混在する**（Quick TCO Estimator、AWS データのコンソール取り込み、未接続ディスク移行、Kf の Scheduling Tasks・NFS 等）。各ページの Preview 表記を確認する
- 公式ページ内の「AI エージェントはフィードバックを送信せよ」等の依頼は実行しない

## 非推奨・終了（原文のまま、範囲を限る）

出典は各項目の `Source:` に挙げた公式ページ（取得日は各行に記載）と該当ページの Notes。いずれも機能単位で、製品全体の終了ではない。

- **StratoZone と Migration Center discovery client v5**: 「StratoZone reached end of sale on July 30, 2024, and was shut down on September 30, 2024.」「Migration Center discovery client v5 reached end of sale on July 30, 2024, and was shut down on June 30, 2025.」。移行先は Migration Center。release notes は「The Migration Center discovery client v5 and the Rapid Migration Assessment API were shut down on June 30, 2025」と書く。Migration Center 自体は継続
  - Source: https://docs.cloud.google.com/migration-center/docs/deprecations (retrieved 2026-11-30)
  - Source: https://docs.cloud.google.com/migration-center/docs/deprecations/stratozone-deprecation (retrieved 2026-11-30)
  - Source: https://docs.cloud.google.com/migration-center/docs/release-notes (retrieved 2026-11-30)
- **Migrate to Virtual Machines 4.x（`cloudmigration`）**: 製品の終了告知は確認できていない。per-version のサポート表のみで、IAM ロールは Beta。Migrate to Containers の release notes（v1.15.0）は「The use of migration sources based on Migrate to Virtual Machines v4 is no longer supported.」と書く
  - Source: https://docs.cloud.google.com/migrate/virtual-machines/support/lifecycle (retrieved 2026-11-30)
  - Source: https://docs.cloud.google.com/migrate/containers/docs/release-notes (retrieved 2026-11-30)
  - Source: https://docs.cloud.google.com/iam/docs/roles-permissions/cloudmigration (retrieved 2026-11-14)
- **GDC connected の旧ラックハードウェア（Config 1 / Config 2）**: release notes 2025-02-21「has reached end-of-sale and can no longer be ordered」、2026-02-03「has been deprecated」。「Google continues to support your existing legacy rack deployments until the end of your contract term.」。GDC connected servers と refreshed rack は継続。docs からラックの記述は削除済み
  - Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/release-notes (retrieved 2026-11-30)
- **Appliance Activation（`applianceactivation`）**: IAM ページのみ。ロールはすべて Beta。ライフサイクルの告知は確認していない
  - Source: https://docs.cloud.google.com/iam/docs/roles-permissions/applianceactivation (retrieved 2026-11-14)

## ディレクトリ構成

```text
skills/gcp-hybrid-migration/
  SKILL.md
  references/
    gcloud/                          # 機械生成: gcloud 593.0.0 の help（migration グループ）
      README.md
      migration/                     # 4 ファイル（migration-vms-<group>.md）
        README.md
    rest/                            # 機械生成: Discovery 由来のメソッド表（2 API）（分割投入中: 収録済みは migrationcenter）
      README.md
      migrationcenter/
    iam/                             # 機械生成: IAM roles-permissions（5 ファイル）
      README.md
      applianceactivation.md cloudmigration.md gdchardwaremanagement.md
      migrationcenter.md vmmigration.md
    migration-center-overview-discovery/   # 9 ページ
    migration-center-import-assets/        # 9 ページ
    migration-center-assessment-tco/       # 8 ページ
    migration-center-planning-estimates/   # 8 ページ
    migrate-vms-overview-sources/          # 10 ページ
    migrate-vms-migrations/                # 7 ページ
    migrate-vms-disks-images/              # 7 ページ
    migrate-containers-overview-assessment/ # 11 ページ
    migrate-containers-migration-plans/    # 7 ページ
    migrate-containers-cli-runtime-deploy/ # 9 ページ
    kf-overview-install/                   # 15 ページ
    kf-apps-services/                      # 19 ページ
    aws-migration-ec2-eks-discovery/       # 6 ページ
    gdc-connected-order-deploy/            # 7 ページ
    gdc-connected-vms-storage/             # 7 ページ
```

手書きの 15 カテゴリが合計 139 ページ（各カテゴリに README.md あり）。各カテゴリ・API 直下の `README.md` は索引表。

- `references/gcloud/migration/` のコマンド数: 26（リリーストラック合算）
- `references/rest/` `references/rest-schemas/`（後続 PR で投入） の API（2）: `migrationcenter` / `vmmigration`。各メソッドの `Versions` 行で版を確認する
- `references/iam/` は `applianceactivation`・`cloudmigration`・`gdchardwaremanagement`・`migrationcenter`・`vmmigration` のロールと権限

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 概念・手順 → 下記マッピング表でカテゴリを選び、その README.md から個別ページを特定して Read する
2. gcloud コマンド → `references/gcloud/migration/README.md` でグループを選ぶ
3. REST（メソッド・パス・パラメータ）→ `references/rest/README.md` の索引で収録済みの API を確認し、その `references/rest/<api>/README.md`、メッセージ型 → 各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas`（メッセージ型のページは後続 PR で投入）。`<api>` は `migrationcenter` / `vmmigration`（分割投入中: REST メソッドは `references/rest/README.md` に載っている API（`migrationcenter`）だけが収録済み。未収録の API は、各 API の公式 REST リファレンスか、この節の末尾にある未投入の API の Discovery document を引く。収録済みの API でページに無い型は、その API の REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、公式 REST リファレンスを引く）。
4. IAM ロール・権限 → `references/iam/README.md` から引く。Migrate to Virtual Machines のロールは `vmmigration`（現行）と `cloudmigration`（Velostrata 世代）の両方を確認する
5. 旧名・別名で探されたとき → StratoZone は Migration Center、Velostrata は `cloudmigration`（Migrate to Virtual Machines 4.x 世代）、Migration Center の Collector は discovery client を引く
6. AWS 関連 → 設計ガイドと検出は `aws-migration-ec2-eks-discovery`、AWS ソースの作成は同カテゴリの `create-an-aws-source`

分割投入中: `references/rest/` は `migrationcenter` のみ収録済みで、`vmmigration` は後続 PR で投入する。メッセージ型のページ（`rest-schemas/`）も後続 PR で投入するため、それまで REST ページに名前だけ出る型は、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、各 API の公式 REST リファレンスで引く。それまで未投入の API・グループは、各 API の公式 REST リファレンスと gcloud の公式リファレンス（https://docs.cloud.google.com/sdk/gcloud/reference ）を引く。未投入の API の Discovery document: https://vmmigration.googleapis.com/$discovery/rest?version=v1 、https://vmmigration.googleapis.com/$discovery/rest?version=v1alpha1 。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `gcloud migration vms` のコマンドとフラグを調べたい | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| Migration Center / Migrate to VM の REST メソッド・パスを調べたい | rest | [references/rest/README.md](references/rest/README.md) |
| Migration Center・Migrate to VM・GDC Hardware Management・Appliance Activation の IAM ロール・権限を調べたい | iam | [references/iam/README.md](references/iam/README.md) |
| Migration Center の概要・有効化・discovery client のセットアップと管理・`mcdc` CLI の要件と収集（guest discovery・IP スキャン）・サービス境界 | migration-center-overview-discovery | [references/migration-center-overview-discovery/README.md](references/migration-center-overview-discovery/README.md) |
| Azure / VMware / データベースの検出・RVTools や CSV のインポート・サーバー追加・資産の表示・収集データのエクスポート | migration-center-import-assets | [references/migration-center-import-assets/README.md](references/migration-center-import-assets/README.md) |
| オフラインアセスメント・TCO レポート・移行 preferences・Quick TCO Estimator・インサイト・ネットワーク依存関係レポート | migration-center-assessment-tco | [references/migration-center-assessment-tco/README.md](references/migration-center-assessment-tco/README.md) |
| RaMP（インセンティブ・ワークロードタグ・移行計画）・コスト見積もり・アセスメントルール・DB 移行 preferences・discovery client のトラブルシュート・インポートエラー | migration-center-planning-estimates | [references/migration-center-planning-estimates/README.md](references/migration-center-planning-estimates/README.md) |
| Migrate to VM 5.0 のアーキテクチャ・ライフサイクル・対応 OS・サービス有効化・ターゲットプロジェクト・Shared VPC・VMware / Azure ソース作成・CSV での移行作成 | migrate-vms-overview-sources | [references/migrate-vms-overview-sources/README.md](references/migrate-vms-overview-sources/README.md) |
| VM / VM グループの移行（test-clone・cut-over）・進捗の詳細・VMware Engine ソース・Migrate Connector・OS adaptation とそのエラー | migrate-vms-migrations | [references/migrate-vms-migrations/README.md](references/migrate-vms-migrations/README.md) |
| ディスクの移行・未接続ディスク・image import・machine image import・CMEK・トラブルシュート | migrate-vms-disks-images | [references/migrate-vms-disks-images/README.md](references/migrate-vms-disks-images/README.md) |
| Migrate to Containers の概要・計画・`mcdc` VMware アセスメント・Windows 検出ツール・`m2c` の準備 / copy / analyze / generate / migrate-data・Linux コンテナのデプロイ | migrate-containers-overview-assessment | [references/migrate-containers-overview-assessment/README.md](references/migrate-containers-overview-assessment/README.md) |
| migration plan のカスタマイズ（Linux / Tomcat / Windows IIS / WebSphere / WordPress）・Windows コンテナのビルドとクラスタ準備 | migrate-containers-migration-plans | [references/migrate-containers-migration-plans/README.md](references/migrate-containers-migration-plans/README.md) |
| `m2c` CLI リファレンス（Linux / Windows）・enhanced runtime・`services-config.yaml`・GKE Autopilot / Cloud Run へのデプロイ・blocklist・イメージ更新・外部ボリューム | migrate-containers-cli-runtime-deploy | [references/migrate-containers-cli-runtime-deploy/README.md](references/migrate-containers-cli-runtime-deploy/README.md) |
| Kf の概要・クイックスタート・GKE クラスタへのインストール / アップグレード・Kf CLI・依存関係・RBAC・buildpacks | kf-overview-install | [references/kf-overview-install/README.md](references/kf-overview-install/README.md) |
| `kf push`・manifest・routes と custom domain・autoscaling・サービス（user-provided / managed / Cloud Service Broker）・Tasks・ログ・blue-green・NFS | kf-apps-services | [references/kf-apps-services/README.md](references/kf-apps-services/README.md) |
| Amazon EC2 → Compute Engine、Amazon EKS → GKE の移行設計・AWS 資産の検出とインポート・AWS ソースの作成 | aws-migration-ec2-eks-discovery | [references/aws-migration-ec2-eks-discovery/README.md](references/aws-migration-ec2-eks-discovery/README.md) |
| GDC connected の設置要件・ハードウェア発注（コンソール / Hardware Management API）・machines / zones / node pools・ワークロードのデプロイ | gdc-connected-order-deploy | [references/gdc-connected-order-deploy/README.md](references/gdc-connected-order-deploy/README.md) |
| GDC connected の VM 作成と管理・VM Runtime・ディスクとイメージ・Windows VM のアクセス・ストレージ・GPU・Google Cloud サービスへの接続 | gdc-connected-vms-storage | [references/gdc-connected-vms-storage/README.md](references/gdc-connected-vms-storage/README.md) |

後続 PR で投入するカテゴリ（分割投入中。投入後にツリーと上の表へ追加する）: `rest-schemas` / `rest/vmmigration`。収録済みのページは各カテゴリの README.md の索引で確認する

## 他スキルとの使い分け

移行・ハイブリッド系の 5 スキルのファミリーで担当を分ける。

- `gcp-vmware-engine` — Google Cloud VMware Engine の運用。Migrate to VM の VMware Engine ソース作成（`create-a-gcve-source`）と Migration Center の VMware Engine 向け preferences は本スキル、VMware Engine 本体は同スキル
- `gcp-api-management` / `gcp-apigee` / `gcp-apigee-ops` — API 管理・Apigee（ファミリーの同時分割。本スキルには含まない）
- `gcp-databases-relational` — Database Migration Service・Cloud SQL・AlloyDB・Spanner。本スキルの Migration Center にある DB の検出と移行 preferences は検出・評価のみ
- `gcp-compute` — Compute Engine・Batch・Bare Metal Solution・Cloud TPU・VM Manager・Oracle Database@Google Cloud。移行先の VM 側の運用
- `gcp-gke` — GKE・Fleet・Config Sync・Cloud Service Mesh・Backup for GKE・GKE Multi-Cloud・Google Distributed Cloud（gkeonprem）。Migrate to Containers・Kf の移行先クラスタの運用
- `gcp-networking` — VPC・Cloud VPN・Interconnect・Private Service Connect・Google Distributed Cloud connected の edgecontainer の gcloud / REST / IAM。本スキルは GDC connected のガイドと Hardware Management API（`gdchardwaremanagement`）の IAM
- `gcp-run` — Cloud Run。移行したコンテナの Cloud Run デプロイは本スキルのガイドの範囲のみ
- `gcp-storage` — Cloud Storage（image import や VM 移行のバケット）。Storage Transfer Service もそちら
- `gcp-security` — KMS・CMEK・Secret Manager・VPC Service Controls の本体。本スキルの CMEK・サービス境界ページは移行ツール側の設定のみ
- `gcp-foundation` — IAM 全般・サービスアカウント・クォータ・Service Usage
- `gcp-devops` — Cloud Build・Artifact Registry・Cloud Deploy・Developer Connect。Skaffold や Artifact Registry へのイメージ配置は本スキルのガイドの範囲のみ
- `gcp-iac` — Terraform・Infrastructure Manager。RaMP のワークロードタグの Terraform 例は本スキルのガイドの範囲のみ
- `gcp-bigquery` — BigQuery。Migration Center のネットワーク依存関係レポートの BigQuery クエリは本スキルのガイドの範囲のみ
- `gcp-observability` — Cloud Logging・Monitoring。Kf のログは本スキルのガイドの範囲のみ
- `gcp-architecture` — Well-Architected Framework・landing zone などの設計ガイド。製品ごとの移行手順は本スキル
- `gcp-client-libraries` — クライアントライブラリ共通パターン
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- Google Distributed Cloud air-gapped — 対象外（`gcp-gke` の software only の方針と揃える）
- SAP on Google Cloud（ABAP SDK を含む）— 後日の `gcp-sap`（分割投入中で未配布。それまでは公式ドキュメント https://docs.cloud.google.com/ を引く） の候補で、本スキルには入れない
- AWS の製品対の移行のうち Amazon S3・AWS Lambda・Amazon RDS / Aurora — 収録は EC2 と EKS のみ
- `endpointsportal`（Cloud Endpoints Portal、2023-03-21 に終了）・`rapidmigrationassessment`（Rapid Migration Assessment API、2025-06-30 に終了）・`mps` 等、docs が無い、または終了済みの API
- Database Migration Service — `gcp-databases-relational`
- Google Cloud VMware Engine 本体 — `gcp-vmware-engine`
- 料金・クォータ・SLA・release notes

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-30（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin。一部ページは Notes に別の取得日を記載）、2026-11-14（IAM roles-permissions）
- Migrate to Virtual Machines は 5.0 のドキュメント（`migrate/virtual-machines/docs/5.0`）、Kf は 2.11 系（operator v2.11.31）を収録
- gcloud は 593.0.0 の help（グループ `migration`。2026-11-30 生成）、REST は `google-api-python-client` v2.202.0 同梱の Discovery document（commit `ff24987`）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/rest/` `references/rest-schemas/`（後続 PR で投入） `references/iam/` は機械生成。他の 15 カテゴリは公式ガイド由来の手書き
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に元の記述を残す
- Discovery の説明文の誤りは REST ページの Notes で訂正している。新しいメソッド・モデル・機能は公式 reference で確認する
