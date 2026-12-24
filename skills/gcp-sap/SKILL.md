---
name: gcp-sap
description: >
  Google Cloud (GCP) の SAP HANA・SAP NetWeaver・Pacemaker HA (SLES / RHEL)・Google Cloud's Agent for SAP (Backint・disk snapshot)・SAP 認定マシンタイプ・Bare Metal Solution for SAP・RISE with SAP。Terraform デプロイ・scale-up / scale-out・fence_gce・ILB VIP・Fast Restart・Oracle / ASE / MaxDB / Db2・LaMa Connector。ABAP SDK・BigQuery Connector は gcp-sap-apps
user-invocable: false
---

# gcp-sap

Google Cloud (GCP) 上で SAP を動かす基盤側（Basis）のスキル。収録範囲は次のとおり。

- 概要・認定・チェックリスト（SAP on Google Cloud の概要、SAP 認定マシンタイプ、RISE with SAP、Business One、ファイル共有、IAM、レジリエンス、Terraform for SAP）
- SAP HANA（planning・Terraform デプロイ・HA（Pacemaker、SLES / RHEL）・scale-out（host auto-failover）・運用・Fast Restart）
- SAP NetWeaver（planning・デプロイ・HA（Pacemaker）・LaMa Connector・運用）
- Google Cloud's Agent for SAP（インストール、Backint、disk snapshot、監視メトリクス、運用）
- Compute Engine ベアメタル上の SAP HANA、Bare Metal Solution 上の SAP NetWeaver
- 他のデータベース（Oracle・SAP ASE・SAP MaxDB・IBM Db2）の planning・デプロイ・MaxDB の HA
- 運用・サポート（アラート、ホストエラー、VM 構成変更、診断情報、既知の問題、HA のトラブルシューティング）、リファレンスアーキテクチャ

参照本文は英語（公式ドキュメントの原語）。**本スキルは手書きのガイドのみで、機械生成ページ（gcloud・REST・IAM）は持たない。** SAP のソリューションガイドには専用の IAM サービスページ・gcloud グループ・Discovery document が無い。ABAP SDK・BigQuery Connector for SAP・SAP データ統合・SecOps for SAP は姉妹スキルの `gcp-sap-apps` が担当する。

## 重要な注意

- **クラスターや本番の SAP HANA 設定を変更するコマンドが多い**（`pcs` / `crm`、Backint の設定変更、`hanadiskrestore`、`global.ini` の編集、fencing・VIP の変更等）。ページの Notes にも注意があるものは、先に非本番環境で試す
- **HA ページは SLES と RHEL の統合ページ**。OS 固有の手順は `### SLES` / `### RHEL` の小節に分かれ、Notes の表で差分を示す。自分の OS の小節のコマンドだけを使う。ページ名が `-rhel` の付くもの（`hana-scaleup-ha-pacemaker-cluster-rhel` 等）は RHEL 専用
- **`console` フェンスのコマンドはプロンプト付き**。`#` は root、`$` は一般ユーザー、`>` は `<sid>adm`（SAP HANA / NetWeaver の管理ユーザー）。実行するときはプロンプトの記号を除く
- **SAP Notes は S-user のログインが必要**。ページでは SAP Note 番号と題名を引用しており、内容は要約していない。本文は SAP のサイトで確認する
- **認定マシンタイプの表は公式の対話型表のデータから生成した**。`sap-overview/sap-certifications.md` の Notes に、データ元の JSON と取得日（2026-12-01）がある。認定の最終判断は公式の表で確認する
- **Deployment Manager のガイドは収録していない**。Terraform 版のガイドのみ。NetWeaver HA の共有ストレージ（NFS / Filestore）の手順は Deployment Manager 版にしか無く、Notes に公式 URL を置いている
- **Agent for SAP は 3.x が現行**（2026-12-24 時点の公式の latest は 3.17、2026-12-15 GA、セキュリティ更新を含む）。旧版（v1 / v2）と旧エージェントは下記のとおり終了・非推奨
- **版表記と取得日は、各ページの本文か出典の日付を最後に更新した時点を示す。** 「(latest)」はその時点の公式表記。取得日が 2026-11-30 のページも、2026-12-24 に出典の SAP ガイド（`docs.cloud.google.com/sap/docs/`）の新旧を比べ、差が無いか、差が導入文の言い換え・版番号・そのページに載せていない節だけのため、日付を据え置いた
- **3.17 で Linux の既定の出力・ログ先が変わった**。`supportbundle` / `performancediagnostics` の出力は `/tmp/google-cloud-sap-agent/` から、`root` は `/var/lib/google-cloud-sap-agent/bundles/`、非 root は `~/.local/state/google-cloud-sap-agent/bundles/` へ。非 root（`SIDadm` 等）の one-time コマンドのログは `~/.local/state/google-cloud-sap-agent/`（`root` は `/var/log/google-cloud-sap-agent/` のまま）。3.16 以前を使う環境はパスを読み替える

## 非推奨・終了（原文のまま、範囲を限る）

出典は各ページの Notes と `https://docs.cloud.google.com/sap/docs/release-notes`（取得 2026-11-30）。告知ごとに対象の範囲を限る。

- **設定パラメーター `fetch_latest_config`**（`agent-for-sap-install` / `agent-for-sap-monitoring`、3.17 で非推奨。`https://docs.cloud.google.com/sap/docs/agent-for-sap/whats-new`、取得 2026-12-24）: 「The `fetch_latest_config` configuration parameter (`collection_configuration.workload_validation_collection_definition.fetch_latest_config`) is deprecated and should be removed from the agent configuration file if present.」
- **Agent for SAP v2**（`agent-for-sap-install`）: 「[September 02, 2025] Support for version 2 of Google Cloud's Agent for SAP ended on July 31, 2025.」。v1 は「[September 13, 2024] Version 1 of Google Cloud's Agent for SAP has reached the end of support.」。v3 は対象外
- **Cloud Storage Backint agent**（`agent-for-sap-backup`）: 「[January 11, 2024] The Cloud Storage Backint agent for SAP HANA is deprecated, and is replaced by the *Backint* feature of version 3.0 of Google Cloud's Agent for SAP.」
- **SAP HANA / SAP NetWeaver の monitoring agent**（`agent-for-sap-monitoring`）: 「[June 05, 2023] Google Cloud's monitoring agent for SAP HANA is deprecated, and is replaced by the *SAP HANA monitoring metrics collection* feature of version 2.0 of Google Cloud's Agent for SAP.」「[February 14, 2023] Google Cloud's monitoring agent for SAP NetWeaver is deprecated, and is replaced by Google Cloud's Agent for SAP.」「[March 01, 2021] Version 1.0 of the Google Cloud monitoring agent for SAP HANA is deprecated. For new installations, use the Google Cloud monitoring agent for SAP HANA V2.0.」
- **gceStorageClient 1.n**（`hana-scaleout-standby`）: 「[February 16, 2021] Version 1.*n* releases of the gceStorageClient for SAP HANA host auto-failover are deprecated.」
- **`sap_hana_ha/template.yaml`**（`hana-ha-terraform`）: 「[November 25, 2020] The `sap_hana_ha/template.yaml` file that is provided by Google Cloud to deploy SAP HANA in a SLES high-availability cluster that uses a virtual IP address (VIP) with an alias-IP implementation is deprecated.」
- **alias IP の VIP**（`hana-planning` / `netweaver-planning`）: 「Alias IP VIP implementations are deprecated for multi-zone HA deployments because, if a zone fails, the reallocation of the alias IP to a node in a different zone can be delayed or time out.」
- **fence agent `gcpstonith`**（`sap-operations-support`）: 「The fence agent `gcpstonith` is active in your configuration. This agent is deprecated and Customer Care has communicated that you must switch to `fence_gce` instead.」
- **N2D の AMD EPYC Rome**（`sap-overview`）: 「[February 27, 2026] The CPU platform AMD EPYC Rome is no longer available for use with N2D machine types.」
- **NetApp CVS**（`sap-overview/filers-for-sap.md`）: 「NetApp Cloud Volumes Services (CVS) for Google Cloud has reached its end of support.」
- **RHEL 7.4〜7.7 for SAP**（`netweaver-planning/netweaver-os-support.md`）: 表の行は「`| RHEL 7.7 for SAP | Deprecated | Deprecated | Deprecated | Discontinued |`」（7.6 / 7.5 / 7.4 も同じ行）
- **BigQuery Connector for SAP のバージョン**（`sap-overview` の versions）: 2.0 未満は Deprecated、2.0 / 2.1 は Supported で end of support の列に September 25, 2023。表は原文のまま。コネクタ本体は `gcp-sap-apps`
- **Deployment Manager**（収録しない。参考として原文を引用）: 「> **Note:** Cloud Deployment Manager reached end of support on December 31, 2025.」（sap-hana-ha-config-sles）、「... reached end of support on March 31, 2026.」（sap-hana-ha-scaleout-config-sles）、「... reaches end of support on March 31, 2026.」（他の SAP ページ）。三つの言い方は SAP のページ間で食い違い、`gcp-iac` は 2026-04-01 と記録している。本スキルは調停しない（`sap-overview/tf-for-sap.md` の Notes）

## ディレクトリ構成

```text
skills/gcp-sap/
  SKILL.md
  references/
    sap-overview/                  # 概要・認定マシンタイプ・チェックリスト・RISE with SAP・Business One・ファイル共有・IAM・Terraform for SAP
      README.md
      <page>.md
    sap-reference-architectures/   # S/4HANA・Business Suite の ERP リファレンスアーキテクチャ
      README.md
      <page>.md
    hana-planning/                 # HANA の planning（OS・ディスク・Fast Restart・HA 計画・DR）
      README.md
      <page>.md
    hana-deployment-terraform/     # Terraform による HANA（scale-up / scale-out）のデプロイ
      README.md
      <page>.md
    hana-ha-terraform/             # Terraform による HANA HA 自動デプロイ（scale-up / scale-out）
      README.md
      <page>.md
    hana-ha-scaleup-pacemaker/     # HANA scale-up HA の手動構成（SLES / RHEL 統合）
      README.md
      <page>.md
    hana-ha-scaleout-pacemaker/    # HANA scale-out HA の手動構成（SLES / RHEL 統合）
      README.md
      <page>.md
    hana-scaleout-standby/         # HANA host auto-failover（standby ノード）
      README.md
      <page>.md
    hana-operations/               # HANA の運用・バックアップ・Fast Restart・SAPHanaSR-angi
      README.md
      <page>.md
    netweaver-planning/            # NetWeaver の planning・OS・HA 計画・DR・Web Dispatcher
      README.md
      <page>.md
    netweaver-deployment/          # NetWeaver のデプロイ（Terraform / 手動）
      README.md
      <page>.md
    netweaver-ha-pacemaker/        # NetWeaver HA の Terraform 構成（SLES / RHEL 統合）
      README.md
      <page>.md
    netweaver-operations/          # NetWeaver の運用・Connector for LaMa
      README.md
      <page>.md
    agent-for-sap-install/         # Agent for SAP の planning・インストール・設定パラメーター・VM fleet
      README.md
      <page>.md
    agent-for-sap-backup/          # Backint・disk snapshot
      README.md
      <page>.md
    agent-for-sap-monitoring/      # Process Monitoring・Workload Manager 評価メトリクス・HANA 監視
      README.md
      <page>.md
    agent-for-sap-operations/      # configure コマンド・ヘルスメトリクス・診断情報・トラブルシューティング
      README.md
      <page>.md
    bare-metal-solution/           # Compute Engine ベアメタル上の HANA・Bare Metal Solution 上の NetWeaver
      README.md
      <page>.md
    other-databases-planning/      # Oracle・ASE / MaxDB・Db2 の planning
      README.md
      <page>.md
    other-databases-deployment/    # Oracle・ASE・Db2 のデプロイ
      README.md
      <page>.md
    other-databases-ha/            # MaxDB の RHEL HA クラスター
      README.md
      <page>.md
    sap-operations-support/        # アラート・ホストエラー・VM 変更・診断情報・既知の問題・HA のトラブルシューティング
      README.md
      <page>.md
```

`gcloud/` `rest/` `rest-schemas/` `iam/` `samples/` `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/<category>/README.md` で目的のページを特定する
3. 該当ページの `.md` を Read する。HA は OS を決めてから `### SLES` / `### RHEL` の小節を読む
4. 製品・版の選択（認定マシンタイプ、OS、HANA の版）は `sap-overview` と `hana-planning` / `netweaver-planning` の os-support ページ。認定の表は `sap-overview/sap-certifications.md` が入口
5. ABAP SDK・BigQuery Connector・データ統合・SecOps は本スキルに無い。`gcp-sap-apps` を引く
6. Workload Manager の SAP 評価・Machine type の一般説明・Backup and DR 本体は他スキル（下記）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| SAP on Google Cloud の概要・BYOL・RISE with SAP・Business One・チェックリスト・ファイル共有・Terraform for SAP | sap-overview | [references/sap-overview/README.md](references/sap-overview/README.md) |
| SAP 認定マシンタイプ・CPU プラットフォーム・ディスクタイプ・HANA の認定条件を確認したい | sap-overview | [references/sap-overview/README.md](references/sap-overview/README.md) |
| S/4HANA・Business Suite の構成・HA / DR・セキュリティ・バックアップの設計 | sap-reference-architectures | [references/sap-reference-architectures/README.md](references/sap-reference-architectures/README.md) |
| HANA の対応 OS・ディスク（Hyperdisk / Persistent Disk）・NetApp Volumes・HA / DR の計画・Fast Restart の計画 | hana-planning | [references/hana-planning/README.md](references/hana-planning/README.md) |
| Terraform で HANA scale-up / scale-out をデプロイしたい | hana-deployment-terraform | [references/hana-deployment-terraform/README.md](references/hana-deployment-terraform/README.md) |
| Terraform で HANA HA（scale-up / scale-out）を自動デプロイしたい | hana-ha-terraform | [references/hana-ha-terraform/README.md](references/hana-ha-terraform/README.md) |
| HANA scale-up HA を手動で構成したい（system replication・HA/DR hooks・ILB・SBD・fence_gce・SAPHana リソース・Active/Active） | hana-ha-scaleup-pacemaker | [references/hana-ha-scaleup-pacemaker/README.md](references/hana-ha-scaleup-pacemaker/README.md) |
| HANA scale-out HA を手動で構成したい（majority maker・SLES / RHEL リソース・failover テスト） | hana-ha-scaleout-pacemaker | [references/hana-ha-scaleout-pacemaker/README.md](references/hana-ha-scaleout-pacemaker/README.md) |
| HANA host auto-failover（standby ノード・gceStorageClient）を構成したい | hana-scaleout-standby | [references/hana-scaleout-standby/README.md](references/hana-scaleout-standby/README.md) |
| HANA の停止・起動・スナップショット・Hyperdisk 設定変更・バックアップ / リカバリ・Fast Restart 変更・SAPHanaSR-angi への更新 | hana-operations | [references/hana-operations/README.md](references/hana-operations/README.md) |
| NetWeaver の planning・対応 OS・HA の計画（ENSA1 / ENSA2）・DR・SAP Web Dispatcher | netweaver-planning | [references/netweaver-planning/README.md](references/netweaver-planning/README.md) |
| NetWeaver VM のデプロイ（Terraform / 手動、Linux / Windows） | netweaver-deployment | [references/netweaver-deployment/README.md](references/netweaver-deployment/README.md) |
| NetWeaver HA（ASCS / ERS・Pacemaker・SAPInstance リソース・failover テスト）を構成したい | netweaver-ha-pacemaker | [references/netweaver-ha-pacemaker/README.md](references/netweaver-ha-pacemaker/README.md) |
| NetWeaver の運用・Connector for LaMa の planning / インストール | netweaver-operations | [references/netweaver-operations/README.md](references/netweaver-operations/README.md) |
| Agent for SAP の機能・料金・IAM・インストール・設定パラメーター・VM fleet への展開 | agent-for-sap-install | [references/agent-for-sap-install/README.md](references/agent-for-sap-install/README.md) |
| Backint の設定・`PARAMETERS.json`・disk snapshot のバックアップ / `hanadiskrestore` | agent-for-sap-backup | [references/agent-for-sap-backup/README.md](references/agent-for-sap-backup/README.md) |
| Process Monitoring・HANA 監視メトリクス・Workload Manager 評価メトリクス（Agent for SAP 側の設定） | agent-for-sap-monitoring | [references/agent-for-sap-monitoring/README.md](references/agent-for-sap-monitoring/README.md) |
| Agent for SAP の configure コマンド・ヘルスメトリクス・更新・アンインストール・診断情報（サポートバンドル）・トラブルシューティング | agent-for-sap-operations | [references/agent-for-sap-operations/README.md](references/agent-for-sap-operations/README.md) |
| Compute Engine ベアメタル（C3 / X4 / X5）上の HANA のバックアップ・移行・メンテナンスイベント、Bare Metal Solution 上の NetWeaver の planning / デプロイ / HA | bare-metal-solution | [references/bare-metal-solution/README.md](references/bare-metal-solution/README.md) |
| Oracle・SAP ASE・SAP MaxDB・IBM Db2 の planning | other-databases-planning | [references/other-databases-planning/README.md](references/other-databases-planning/README.md) |
| Oracle・SAP ASE・IBM Db2 のデプロイ | other-databases-deployment | [references/other-databases-deployment/README.md](references/other-databases-deployment/README.md) |
| SAP MaxDB の RHEL HA クラスターを構成したい | other-databases-ha | [references/other-databases-ha/README.md](references/other-databases-ha/README.md) |
| SAP HA のアラートポリシー・ホストエラー・VM 構成変更・診断情報・既知の問題・HA のトラブルシューティング（`fence_gce` 移行、ILB のローカルルート等） | sap-operations-support | [references/sap-operations-support/README.md](references/sap-operations-support/README.md) |

## 他スキルとの使い分け

- `gcp-sap-apps` — 姉妹スキル。ABAP SDK for Google Cloud・BigQuery Connector for SAP・Vertex AI SDK for ABAP（Agent Platform SDK for ABAP）・SAP Datasphere / Data Services・Google SecOps for SAP。本スキルは SAP を動かす基盤（HANA・NetWeaver・HA・Agent for SAP）
- `gcp-compute` — 認定マシンタイプの一般説明・M シリーズ・Bare Metal Solution 製品本体のドキュメント。SAP の認定表と SAP on Bare Metal Solution は本スキル（`sap-overview`・`bare-metal-solution`）
- `gcp-storage` — Backup and DR・Filestore・NetApp Volumes。HANA の Backint（Agent for SAP の機能）は本スキル（`agent-for-sap-backup`）
- `gcp-devops` — Workload Manager の SAP 評価・Guided Deployment。Agent for SAP 側の設定（評価メトリクス収集）は本スキル（`agent-for-sap-monitoring`）
- `gcp-hybrid-migration` — Migration Center の SAP sizing
- `gcp-iac` — Terraform 一般と Deployment Manager の終了。SAP 向けの Terraform module（`sap_hana` 等）の使い方は本スキル
- `gcp-integration` — Application Integration の SAP トリガー
- `gcp-data-pipelines` — Cloud Data Fusion
- `gcp-bigquery` — BigQuery 本体。BigQuery Connector for SAP は `gcp-sap-apps`
- `gcp-agent-platform` / `gcp-agent-platform-ml` — Agent Platform 本体と ML 運用。ABAP からの利用は `gcp-sap-apps`
- `gcp-security` / `gcp-foundation` — Cloud KMS・Secret Manager・IAM の基盤・認証。SAP 向けの IAM ロール・サービスアカウントの前提は本スキル（`sap-overview/iam-for-sap.md`・`agent-for-sap-install`）
- `gcp-observability` — Cloud Monitoring・Cloud Logging 一般。SAP 向けの定義済みアラートポリシーは本スキル（`sap-operations-support/alerting-policies.md`）
- `gcp-networking` / `gcp-load-balancing` — VPC・Cloud NAT・ILB の一般。SAP HA の VIP / ILB の構成手順は本スキル（`hana-ha-*`・`netweaver-ha-pacemaker`）
- `gcp-services-index` — 製品名から担当スキルを引く索引
- `gws` / `google-gemini-api` — Google Chat・Gemini Developer API は別スキル（SAP との連携は `gcp-sap-apps`）

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（`https://docs.cloud.google.com/sap/docs/` 配下）。

- **Deployment Manager のガイド**（SAP の DM テンプレート各ページ）— Deployment Manager は終了（上記の引用）。Terraform 版を収録。DM は `gcp-iac`
- **NetWeaver HA の Deployment Manager 版の対**（`netweaver-ha-config-sles` / `-rhel`）— VM 作成が DM のため。Terraform 版（`netweaver-ha-pacemaker`）で手順は通る。共有ストレージの手順は DM 版にしか無い
- **Db2 HA のデプロイ**（`sap-ibm-db2-ha-deployment-guide`）— Deployment Manager の手順のみで Terraform 版が無い。Db2 の HA の計画は `sap-ibm-db2-planning-guide`
- **VIP 移行ガイド 4 件**（HANA HA / NetWeaver HA の SLES・RHEL）— alias IP の VIP から ILB への 1 回限りの旧構成の移行手順。非推奨の事実は planning ページに残る
- **Hyperdisk / ディスクレイアウトの移行 2 件**（Persistent Disk から Hyperdisk、unified から split disk layout）— 1 回限りの細部の手順。推奨は `hana-planning` に収録
- **Hyperdisk の対話型 sizer**（HANA planning のストレージ表）— JavaScript が JSON を読んで計算する対話型計算機で、静的な表ではないため。`hana-planning` の Notes で公式ページを案内
- **索引・ランディング・25 行以下のスタブ**（`netweaver-guides`・`sap-hana-guides`・`oracle-all-guides` 等）— リンクの列挙のみ
- **SAP BTP の service broker**（`scp-cf-gcp-service-broker-guide`）— 原文が「**DEPRECATED:** This solution is deprecated.」
- **ABAP SDK のクラスリファレンス**（`googcl_*`）— `gcp-sap-apps` の対象外として整理。ガイドのみ
- SAP Notes の内容（S-user が必要。番号と題名の引用のみ）

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-30（ガイド。2026-12-24 に SAP ガイドの新旧を比べ、HANA・ASE・MaxDB・Business One などの 82 ページは今の原文と全文を照合。更新したページの出典の日付を変更し、ほかは据え置き。SAP ガイド以外の出典（Compute Engine・gcloud reference など）は、比べていないものがある。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）
- 認定マシンタイプの JSON（`sap_certification_data.json`）: 取得 2026-12-01
- gcloud の help の版: 593.0.0（本スキルに機械生成ページは無く、help 由来の例は各ページの出典に従う）
- 版: Agent for SAP 3.x（2026-12-24 時点の latest は 3.17）。HANA・NetWeaver の対応版は各ページ（`hana-os-support`・`netweaver-os-support`）が正
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- 公式の統合: SLES / RHEL の対、`checklist-sap`、RISE with SAP（`sap-overview/overview-of-sap-on-google-cloud.md` の `### RISE with SAP`）は本スキルで 1 ページにまとめた
- 新しいフラグ・機能は公式 reference で確認する
