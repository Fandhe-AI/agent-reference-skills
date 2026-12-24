---
name: gcp-compute
description: >
  Google Cloud (GCP) の Compute Engine (VM・gcloud compute)・マシンファミリー・マシンタイプ・MIG・インスタンステンプレート・オートスケーラー・Persistent Disk・Hyperdisk・スナップショット・イメージ・Spot VM・予約 / CUD・GPU・Cloud TPU。Batch・VM Manager (OS Config)・sole-tenant・Shielded VM / Confidential VM / Confidential Space・OS Login / シリアルコンソール・Bare Metal Solution・Cluster Director・Oracle Database@Google Cloud。GKE は gcp-gke、Cloud Run は gcp-run とは別。
user-invocable: false
---

# gcp-compute

Google Cloud (GCP) のコンピュート系スキル。Compute Engine の VM インスタンス（作成・停止 / 削除・メタデータと起動スクリプト・SSH / OS Login / シリアルコンソール・サービスアカウントと Shielded VM）、マシンファミリー / マシンタイプ（汎用・コンピューティング最適化・メモリ最適化・アクセラレータ最適化・Arm）、ディスク（Persistent Disk・Hyperdisk・ローカル SSD）・スナップショット・イメージ・マシンイメージ、インスタンステンプレート・MIG（マネージドインスタンスグループ）・オートスケーラー、容量（Spot VM・Flex-start VM・予約・確約利用割引 CUD）、ホストメンテナンス・sole-tenant ノード、GPU、Cloud TPU（Compute Engine 経由）を扱う。加えて VM Manager（OS Config）、Batch、Bare Metal Solution、Cluster Director、Confidential Computing（Confidential VM / Confidential Space）、Oracle Database@Google Cloud と、gcloud 5 グループ・REST（Discovery）・IAM ロールを収録する。

参照本文は英語（公式ドキュメント・`gcloud help` の原語）。旧称・移行の対応は preemptible VM → Spot VM、Cloud TPU API（`Node` / `QueuedResource`）→ Compute Engine の TPU（Cloud TPU API は legacy 扱い）。

機械生成の `gcloud compute` / `compute` REST / `roles/compute.*` のページは、Compute Engine API と `compute` gcloud グループに属する次のリソースも含む。VPC ネットワーク、ファイアウォール規則 / ポリシー、ルート、Cloud Router、VPN、Interconnect、Cloud NAT、ロードバランシングのリソース（バックエンドサービス、転送ルール、URL マップ、ヘルスチェック、SSL 証明書）、Cloud Armor セキュリティポリシー。これらのコマンド・メソッド・ロールは本スキルで引けるが、概念・手順のガイドは本スキルに無い（`gcp-networking`・`gcp-load-balancing`・`gcp-security` の担当）。

## 補助ファイル（SKILL.md から分けた節）

次のファイルは SKILL.md から分けた節で、原文のまま置いている。読む条件に当てはまるときだけ開く。

| 読む条件 | ファイル |
| --- | --- |
| `references/` 配下の全カテゴリの配置、各カテゴリの担当範囲、gcloud グループ・REST API・IAM サービスの一覧を確認するとき | [layout.md](layout.md) |
| 「収録していない」と答える前に、料金・対象外を確認するとき、料金ページの URL が要るとき | [coverage.md](coverage.md) |
| 取得日・gcloud の版・ライセンス・非推奨 / サポート終了の日付・既知の制約を確認するとき | [freshness.md](freshness.md) |

## ディレクトリ構成

カテゴリ単位の短い一覧。各 `references/<カテゴリ>/README.md` が索引。下位ディレクトリ・ページ名・gcloud グループ・REST API・IAM サービスの全一覧は [layout.md](layout.md) を読む。

```text
skills/gcp-compute/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-12-01）/ 596.0.1（取得 2026-12-23）
    iam/                          # 機械生成: IAM roles-permissions reference、取得日は各ページの Notes
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
    compute-overview/
    compute-machine-types/
    compute-machine-families/
    compute-instances/
    compute-instance-lifecycle/
    compute-metadata-scripts/
    compute-access-ssh/
    compute-security/
    compute-disks/
    compute-snapshots-images/
    compute-instance-groups/
    compute-autoscaling/
    compute-capacity/
    compute-host-tenancy/
    compute-gpus/
    vm-manager/
    batch/
    cloud-tpu/
    bare-metal-solution/
    cluster-director/
    confidential-computing/
    oracle-database/
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. gcloud コマンド → 下記マッピング表で `gcloud` を選び、`references/gcloud/compute/README.md`（`gcloud compute`）、`references/gcloud/batch/README.md`、`references/gcloud/bms/README.md`、`references/gcloud/cluster-director/README.md`、`references/gcloud/oracle-database/README.md` からグループページ・コマンドページを引く。`gcloud compute tpus`（legacy Cloud TPU API）と `gcloud compute os-config`（VM Manager）は独立したグループではなく `compute` グループ配下のため、`references/gcloud/compute/` の `compute-tpus-*` / `compute-os-config-*` を引く。GA は gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）
2. REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`、メッセージ型 → `references/rest-schemas/<api>/README.md`。`<api>` は `compute` / `batch` / `baremetalsolution` / `hypercomputecluster` / `oracledatabase` / `osconfig` / `tpu`。VPC・ファイアウォール・LB・Cloud Armor の REST も `compute` に入る
3. IAM ロール・権限 → `references/iam/README.md` の索引から `<service>.md` を引く。`compute` は `compute-1.md`〜`compute-15.md` に分割されているため、ロール ID（例: `roles/compute.instanceAdmin.v1`）で `references/iam/` 配下を grep して該当ファイルを特定する。ロール ID のサービス接頭辞（`roles/osconfig.*` → `osconfig.md`、`roles/batch.*` → `batch.md`、`roles/tpu.*` → `tpu-1.md` / `tpu-2.md` 等）で他サービスを選ぶ
4. 概念・手順 → 下記マッピング表でガイドのカテゴリを選び、その README.md から個別ページを特定して Read する（ガイド直下に README.md は無く、各カテゴリ（サブディレクトリ）に README.md がある）
5. VPC・ファイアウォール・Cloud NAT・VPN・ロードバランサー・Cloud Armor は、コマンド・メソッド・ロールのみ機械生成ページ（手順 1〜3）にある。概念・設計の説明は本スキルに無い
6. 非推奨・サポート終了を確認するときは、まず `compute-overview/deprecations.md`（一覧表）、CSEK は加えて `compute-security/csek-deprecation-in-compute-engine.md`、legacy Cloud TPU API は `cloud-tpu/tpus-in-compute-engine.md`、preemptible VM との関係は `compute-capacity/spot.md` を引く

`samples/` と `scripts/` は本スキルに無い。コマンドは `references/gcloud/` を引く。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| gcloud のコマンド・フラグを調べたい（compute / batch / bms / cluster-director / oracle-database の 5 グループ） | gcloud | [references/gcloud/README.md](references/gcloud/README.md) |
| `gcloud compute`（instances・disks・instance-templates・instance-groups・images・snapshots・reservations、および compute tpus・compute os-config、ネットワーク / LB / Cloud Armor 系）のフラグを調べたい | gcloud/compute | [references/gcloud/compute/README.md](references/gcloud/compute/README.md) |
| `gcloud batch` のジョブ・タスクのコマンドを調べたい | gcloud/batch | [references/gcloud/batch/README.md](references/gcloud/batch/README.md) |
| `gcloud bms`（Bare Metal Solution のインスタンス・ボリューム・ネットワーク）のフラグを調べたい | gcloud/bms | [references/gcloud/bms/README.md](references/gcloud/bms/README.md) |
| `gcloud cluster-director` のコマンドを調べたい | gcloud/cluster-director | [references/gcloud/cluster-director/README.md](references/gcloud/cluster-director/README.md) |
| `gcloud oracle-database`（Exadata・VM クラスタ・Autonomous Database・ODB Network）のフラグを調べたい | gcloud/oracle-database | [references/gcloud/oracle-database/README.md](references/gcloud/oracle-database/README.md) |
| ロール ID の権限一覧・事前定義ロールを調べたい（`roles/compute.*` / `roles/osconfig.*` / `roles/batch.*` / `roles/tpu.*` / `roles/baremetalsolution.*` / `roles/oracledatabase.*` 等） | iam | [references/iam/README.md](references/iam/README.md) |
| REST のメソッド・パスを調べたい（Compute Engine API・Batch API・Cloud TPU API・OS Config API・Bare Metal Solution API・Cluster Director（hypercomputecluster）・Oracle Database API） | rest | [references/rest/README.md](references/rest/README.md) |
| 各 API のメソッド | rest/compute、rest/batch、rest/baremetalsolution、rest/hypercomputecluster、rest/oracledatabase、rest/osconfig、rest/tpu | [references/rest/compute/README.md](references/rest/compute/README.md)、[references/rest/batch/README.md](references/rest/batch/README.md)、[references/rest/baremetalsolution/README.md](references/rest/baremetalsolution/README.md)、[references/rest/hypercomputecluster/README.md](references/rest/hypercomputecluster/README.md)、[references/rest/oracledatabase/README.md](references/rest/oracledatabase/README.md)、[references/rest/osconfig/README.md](references/rest/osconfig/README.md)、[references/rest/tpu/README.md](references/rest/tpu/README.md) |
| REST のリクエスト・レスポンスのメッセージ型を調べたい | rest-schemas | [references/rest-schemas/README.md](references/rest-schemas/README.md) |
| 各 API のメッセージ型（Instance / Disk / InstanceTemplate / Reservation、Job / Task、Node、OsPolicyAssignment 等） | rest-schemas/compute、rest-schemas/batch、rest-schemas/baremetalsolution、rest-schemas/hypercomputecluster、rest-schemas/oracledatabase、rest-schemas/osconfig、rest-schemas/tpu | [references/rest-schemas/compute/README.md](references/rest-schemas/compute/README.md)、[references/rest-schemas/batch/README.md](references/rest-schemas/batch/README.md)、[references/rest-schemas/baremetalsolution/README.md](references/rest-schemas/baremetalsolution/README.md)、[references/rest-schemas/hypercomputecluster/README.md](references/rest-schemas/hypercomputecluster/README.md)、[references/rest-schemas/oracledatabase/README.md](references/rest-schemas/oracledatabase/README.md)、[references/rest-schemas/osconfig/README.md](references/rest-schemas/osconfig/README.md)、[references/rest-schemas/tpu/README.md](references/rest-schemas/tpu/README.md) |
| Compute Engine の概要・インスタンスの概念・リージョンとゾーン・割り当て・インスタンスのライフサイクル・プロビジョニングモデル・VM の作成と起動・廃止一覧 | compute-overview | [references/compute-overview/README.md](references/compute-overview/README.md) |
| 停止 / 一時停止 / リセットの違い・グローバル / リージョン / ゾーンリソース | compute-overview | [references/compute-overview/README.md](references/compute-overview/README.md) |
| マシンファミリー・シリーズ・タイプの体系・コンピューティング最適化・メモリ最適化・Arm VM | compute-machine-types | [references/compute-machine-types/README.md](references/compute-machine-types/README.md) |
| 汎用マシン（C4 / N4 / C3 / N2 / E2 / N1 / Tau）・カスタムマシンタイプ・アクセラレータ最適化マシン（A4 / A3 / A2 / G4 / G2）を選びたい | compute-machine-families | [references/compute-machine-families/README.md](references/compute-machine-families/README.md) |
| インスタンス作成の方法と構成オプション・インスタンステンプレートを作りたい・HA controller（Preview）で別ゾーンへフェイルオーバーしたい | compute-instances | [references/compute-instances/README.md](references/compute-instances/README.md) |
| VM の停止・再起動・削除（課金への影響を含む） | compute-instance-lifecycle | [references/compute-instance-lifecycle/README.md](references/compute-instance-lifecycle/README.md) |
| メタデータサーバー・定義済みメタデータキー・起動スクリプト・シャットダウンスクリプト・ゲスト環境・ゲストエージェント | compute-metadata-scripts | [references/compute-metadata-scripts/README.md](references/compute-metadata-scripts/README.md) |
| VM への SSH 接続・OS Login の設定・IAP TCP 転送・シリアルポート出力・シリアルコンソール | compute-access-ssh | [references/compute-access-ssh/README.md](references/compute-access-ssh/README.md) |
| Compute Engine の IAM・サービスアカウントの VM への付与・組織ポリシーの制約・Shielded VM・整合性モニタリング・CSEK の廃止 | compute-security | [references/compute-security/README.md](references/compute-security/README.md) |
| Persistent Disk・Hyperdisk（性能）・ローカル SSD・ディスク暗号化（Google 管理鍵 / CMEK / CSEK） | compute-disks | [references/compute-disks/README.md](references/compute-disks/README.md) |
| スナップショット・インスタントスナップショット・スナップショットスケジュール・リージョン PD・イメージ・イメージファミリー・マシンイメージ・OS イメージのライフサイクル | compute-snapshots-images | [references/compute-snapshots-images/README.md](references/compute-snapshots-images/README.md) |
| インスタンスグループ・インスタンステンプレート・ゾーン / リージョン MIG・自動修復・MIG の更新（proactive / opportunistic）・ステートフル MIG | compute-instance-groups | [references/compute-instance-groups/README.md](references/compute-instance-groups/README.md) |
| オートスケーラー・CPU 使用率 / LB 処理能力 / 複数シグナルによるスケーリング・予測自動スケーリング・スケールインの制御 | compute-autoscaling | [references/compute-autoscaling/README.md](references/compute-autoscaling/README.md) |
| Spot VM・Flex-start VM・予約・将来の予約・確約利用割引（CUD） | compute-capacity | [references/compute-capacity/README.md](references/compute-capacity/README.md) |
| ライブマイグレーション・ホストメンテナンスのポリシー・sole-tenant ノード・VM テナンシー | compute-host-tenancy | [references/compute-host-tenancy/README.md](references/compute-host-tenancy/README.md) |
| GPU の種類・マシンシリーズ別の GPU・GPU ドライバのインストール・GPU VM のホストメンテナンス | compute-gpus | [references/compute-gpus/README.md](references/compute-gpus/README.md) |
| VM Manager（OS Config）のセットアップ・OS パッチ管理・OS ポリシー・OS インベントリ | vm-manager | [references/vm-manager/README.md](references/vm-manager/README.md) |
| Batch のジョブ作成・実行・VM の OS 環境・ネットワーク・認証・タスクの再試行・タイムアウト・クォータ | batch | [references/batch/README.md](references/batch/README.md) |
| Cloud TPU の概要・システムアーキテクチャ・Compute Engine での TPU VM / MIG の作成・TPU のリージョンとゾーン・TPU7x / v6e / v5p / v5e・legacy Cloud TPU API との対応 | cloud-tpu | [references/cloud-tpu/README.md](references/cloud-tpu/README.md) |
| Bare Metal Solution の概要・計画・セットアップ（VLAN アタッチメント・ルーティング）・IAM・セキュリティ・メンテナンス・SSH 鍵 | bare-metal-solution | [references/bare-metal-solution/README.md](references/bare-metal-solution/README.md) |
| Cluster Director（Slurm クラスタ）の作成・マシンタイプ・消費オプション・接続・クォータ・OS イメージ | cluster-director | [references/cluster-director/README.md](references/cluster-director/README.md) |
| Confidential VM（対応構成・作成・構成証明・組織ポリシーによる強制）・Confidential Space のワークロード | confidential-computing | [references/confidential-computing/README.md](references/confidential-computing/README.md) |
| Oracle Database@Google Cloud の概要・環境準備・ODB Network・Exadata Infrastructure・Autonomous AI Database・IAM・クォータ | oracle-database | [references/oracle-database/README.md](references/oracle-database/README.md) |

## 他スキルとの使い分け

- `gcp-gke` — GKE。GKE のノードは Compute Engine VM で動くが、node pools の設定と GKE 上の GPU / TPU ワークロードは `gcp-gke` が担当。本スキルは VM 単体・MIG・ディスク・GPU・TPU の Compute Engine 側
- `gcp-run` — Cloud Run・Cloud Run functions・App Engine・Cloud Tasks・Cloud Scheduler・Cloud Workstations
- `gcp-foundation` — IAM の基盤（allow / deny policy・サービスアカウント・Workload Identity Federation）・リソース階層・ADC・課金・クォータ。OS Login API と組織レベルの OS Login 管理は `gcp-foundation`、VM 側の SSH / OS Login の設定は本スキル（`compute-access-ssh`）。本スキルは各製品の IAM ロール（`references/iam/`）と、Compute Engine の IAM 概要・VM に付与するサービスアカウントのガイド（`compute-security`）
- `gcp-cli` — gcloud 全般のインストール・設定・認証・出力フォーマット。`gcloud compute` / `batch` / `bms` / `cluster-director` / `oracle-database` のコマンドは本スキル
- `gcp-client-libraries` — Node.js / Python / Rust のクライアントライブラリ共通パターン（ADC・リトライ・LRO）。Compute Engine 向けのクライアントコード例は本スキルに無い
- `gcp-storage` — Cloud Storage のバケット・Storage Transfer Service・Filestore・Managed Lustre・NetApp Volumes 本体。VM に接続するディスク（Persistent Disk・Hyperdisk・ローカル SSD）は本スキル
- `gcp-databases-relational` — Cloud SQL・AlloyDB・Spanner など。Oracle Database@Google Cloud は本スキル（`oracle-database`）
- `gcp-services-index` — 製品名から担当スキルを引く索引。担当が不明なときの入口
- `nvidia-cuda` — GPU 上の CUDA プログラミング（CUDA C++ / PTX / CUTLASS）。Compute Engine VM への GPU ドライバのインストールと GPU マシンシリーズの選択は本スキル（`compute-gpus`）
- `docker` — コンテナーイメージ・Dockerfile・Docker Engine。Compute Engine のコンテナー起動エージェントは非推奨（`freshness.md`）で、イメージの作り方はそちら
- `anthropic-models-sdks` / `openai-api-core` / `openai-agents` — LLM の batch API（Message Batches 等）は Google Cloud の Batch（ジョブスケジューラー）とは無関係
- `apple-intelligence` — Apple のオンデバイス AI。Confidential Computing（Confidential VM / Confidential Space）とは無関係
- `gcp-networking` — VPC・ファイアウォール・Cloud DNS・Cloud NAT・VPN / Interconnect の概念と手順。これらのコマンド・メソッド・ロールは本スキルの機械生成ページ（`compute` グループ）にある
- `gcp-load-balancing` — Cloud Load Balancing（バックエンドサービス・転送ルール・URL マップ・ヘルスチェック・SSL 証明書）・Cloud CDN の概念と手順。これらのコマンド・メソッド・ロールは本スキルの機械生成ページ（`compute` グループ）にある
- `gcp-security` / `gcp-security-compliance` — Cloud KMS（CMEK の鍵管理）・IAP 本体・Cloud Armor（`gcp-security`）、Security Command Center（`gcp-security-compliance`）。VM 側の Shielded VM / Confidential VM と、IAP TCP 転送による SSH の接続手順は本スキル
- `gcp-observability` — Cloud Logging・Cloud Monitoring・Ops Agent
- `gcp-iac` — Terraform
- `gcp-hybrid-migration` — Migrate to Virtual Machines・Migration Center
- `gcp-vmware-engine` — Google Cloud VMware Engine
