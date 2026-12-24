# gcp-compute: ディレクトリ構成

SKILL.md から分けた節。原文のまま置いている。同じ階層の補助ファイル（layout.md・coverage.md・freshness.md）は、ツリーの先頭に載せている。

## ディレクトリ構成

```text
skills/gcp-compute/
  SKILL.md
  layout.md                       # ディレクトリ構成の全一覧（SKILL.md から分離）
  coverage.md                     # 収録範囲・対象外（SKILL.md から分離）
  freshness.md                    # 取得日・版・ライセンス・非推奨・既知の制約（SKILL.md から分離）
  references/
    gcloud/                       # 機械生成: gcloud 593.0.0（取得 2026-11-14 / 2026-12-01）/ 596.0.1（取得 2026-12-23）
      README.md
      compute/
        README.md                 # gcloud compute（Compute Engine 全般に加え、ネットワーク・LB・Cloud Armor 系、compute tpus、compute os-config を含む）
        compute-<group>.md        # 例: compute-addresses.md / compute-ssl-certificates.md
        compute-<group>-<cmd>.md  # GA は gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（例: compute-instances-create-with-container.md）
      batch/
        README.md                 # gcloud batch
      bms/
        README.md                 # gcloud bms（Bare Metal Solution）
        bms-<group>.md            # 例: bms-instances.md / bms-volumes.md / bms-networks.md
      cluster-director/
        README.md                 # gcloud cluster-director
      oracle-database/
        README.md                 # gcloud oracle-database
        oracle-database-<group>.md  # 例: oracle-database-db-systems.md / oracle-database-odb-networks-1.md
    iam/                          # 機械生成: IAM roles-permissions reference、取得日は各ページの Notes
      README.md
      <service>.md                # compute は compute-1.md〜compute-15.md の 15 分割。他に osconfig / batch / tpu-1・2 / baremetalsolution / hypercomputecluster / oracledatabase-1・2 / confidentialcomputing / autoscaling / oci
    rest/                         # 機械生成: Discovery 由来のメソッド表、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # compute / batch / baremetalsolution / hypercomputecluster / oracledatabase / osconfig / tpu
    rest-schemas/                 # 機械生成: Discovery 由来のメッセージスキーマ、取得 2026-11-14 / 2026-12-23
      README.md
      <api>/
        README.md                 # rest/ と同じ 7 API。compute は compute-1.md〜compute-15.md の 15 分割
    compute-overview/             # 公式ガイド由来（手書き）: 概要・インスタンスの概念・停止 / 一時停止 / リセットの違い・リージョンとゾーン・割り当て・ライフサイクル・プロビジョニングモデル・作成と起動・廃止一覧
      README.md
      <page>.md                   # 例: deprecations.md / create-start-instance.md
    compute-machine-types/        # マシンリソースの体系・コンピューティング最適化・メモリ最適化・Arm VM
      README.md
      <page>.md
    compute-machine-families/     # 汎用マシンファミリー（C4 / N4 / C3 / N2 / E2 / N1 / Tau 等、カスタムマシンタイプ）・アクセラレータ最適化マシン（A4 / A3 / A2 / G4 / G2 等）
      README.md
      <page>.md
    compute-instances/            # インスタンス作成の方法と構成オプション・インスタンステンプレートの作成・HA controller（Preview）
      README.md
      <page>.md                   # 例: instance-creation-overview.md / create-instance-templates.md
    compute-instance-lifecycle/   # インスタンスの停止と再起動・削除
      README.md
      <page>.md
    compute-metadata-scripts/     # メタデータサーバー・定義済みメタデータキー・起動 / シャットダウンスクリプト・ゲスト環境・ゲストエージェント
      README.md
      <page>.md
    compute-access-ssh/           # アクセス方法の概要・標準 SSH・OS Login・IAP TCP 転送による SSH・シリアルポート出力・シリアルコンソール
      README.md
      <page>.md
    compute-security/             # アクセス制御・IAM・サービスアカウント・組織ポリシー・Shielded VM・整合性モニタリング・CSEK の廃止告知
      README.md
      <page>.md                   # 例: csek-deprecation-in-compute-engine.md
    compute-disks/                # ストレージの選択肢・Persistent Disk・Hyperdisk・ローカル SSD・ディスク暗号化
      README.md
      <page>.md
    compute-snapshots-images/     # データ保護・スナップショット・インスタントスナップショット・スケジュール・リージョン PD・イメージ・イメージファミリー・マシンイメージ・OS イメージのライフサイクル
      README.md
      <page>.md
    compute-instance-groups/      # インスタンスグループ・インスタンステンプレート・ゾーン / リージョン MIG・自動修復・更新・ステートフル MIG
      README.md
      <page>.md
    compute-autoscaling/          # オートスケーラー・CPU / LB 処理能力 / 複数シグナル・予測自動スケーリング・判断の読み方
      README.md
      <page>.md
    compute-capacity/             # Spot VM・Flex-start VM・予約・将来の予約・確約利用割引（CUD）
      README.md
      <page>.md                   # 例: spot.md
    compute-host-tenancy/         # ライブマイグレーション・ホストメンテナンス・ホストオプション・sole-tenant ノード・VM テナンシー
      README.md
      <page>.md
    compute-gpus/                 # GPU の概要・種類と機能・マシンシリーズ別 GPU・ドライバのインストール・GPU VM のホストメンテナンス
      README.md
      <page>.md
    vm-manager/                   # VM Manager（OS Config）: 概要・セットアップ・OS パッチ管理・OS ポリシー・OS インベントリ
      README.md
      <page>.md
    batch/                        # Batch: 概要・ジョブの作成と実行・サンプルジョブ・VM の OS 環境・ネットワーク・認証・再試行・タイムアウト・クォータ
      README.md
      <page>.md
    cloud-tpu/                    # Cloud TPU: 概要・アーキテクチャ・Compute Engine の TPU・TPU マシンタイプ・TPU VM / MIG の作成・リージョン・TPU7x / v6e / v5p / v5e・計画
      README.md
      <page>.md                   # 例: tpus-in-compute-engine.md
    bare-metal-solution/          # Bare Metal Solution: 概要・計画・セットアップ・IAM・セキュリティ・メンテナンス・SSH 鍵
      README.md
      <page>.md
    cluster-director/             # Cluster Director: 概要・クラスタ作成・マシンタイプ・消費オプション・Slurm・接続・クォータ・ネットワーク・ストレージ・OS イメージ（Cluster Toolkit / AI Hypercomputer の概要各 1 件を含む）
      README.md
      <page>.md
    confidential-computing/       # Confidential Computing: Confidential VM（対応構成・作成・構成証明・組織ポリシー）・Confidential Space
      README.md
      <page>.md
    oracle-database/              # Oracle Database@Google Cloud: 概要・環境準備・リージョン・IAM・ODB Network・Exadata Infrastructure・Autonomous AI Database・クォータ
      README.md
      <page>.md
```

`references/gcloud/` が担当する gcloud グループ（5）:

- `compute`（Compute Engine。`instances` / `disks` / `instance-templates` / `instance-groups` / `images` / `snapshots` / `reservations` / `machine-types` 等に加え、`compute tpus`（legacy Cloud TPU API の CLI）と `compute os-config`（VM Manager）が同じグループ内にある。ネットワーク・LB・Cloud Armor 系の `networks` / `firewall-rules` / `routers` / `interconnects` / `forwarding-rules` / `url-maps` / `security-policies` 等もここに含まれる）
- `batch`（Batch）
- `bms`（Bare Metal Solution）
- `cluster-director`（Cluster Director）
- `oracle-database`（Oracle Database@Google Cloud）

`references/rest/` `references/rest-schemas/` の API（7）: `compute`（Compute Engine API）/ `batch` / `baremetalsolution` / `hypercomputecluster`（Cluster Director）/ `oracledatabase` / `osconfig`（VM Manager）/ `tpu`（Cloud TPU API）。

`references/iam/` のサービス: `compute`（15 分割）/ `osconfig` / `batch` / `tpu`（2 分割） / `baremetalsolution` / `hypercomputecluster` / `oracledatabase`（2 分割）/ `confidentialcomputing` / `autoscaling` / `oci`。
