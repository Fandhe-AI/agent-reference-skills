# gcp-compute: 料金 / 対象外（収録範囲の外）

SKILL.md から分けた節。原文のまま置いている。

## 料金

料金は転記していない。次のページで確認する（2026-11-17 に取得できることを確認した URL）。

- Compute Engine（VM・GPU）: https://cloud.google.com/products/compute/pricing
- ディスクとイメージ: https://cloud.google.com/compute/disks-image-pricing
- VM Manager: https://cloud.google.com/compute/vm-manager/pricing
- Batch: https://cloud.google.com/batch/pricing
- Cloud TPU: https://cloud.google.com/tpu/pricing
- Bare Metal Solution: https://cloud.google.com/bare-metal/pricing
- Cluster Director: https://cloud.google.com/cluster-director/pricing
- Confidential Computing: https://cloud.google.com/confidential-computing/pricing

Oracle Database@Google Cloud の料金は、公式ドキュメント内に Oracle 側のリンク（https://www.oracle.com/cloud/google/oracle-database-at-google-cloud/pricing/）があるが、未確認。

## 対象外

次は収録していない。必要なときは公式ドキュメントを確認する（https://docs.cloud.google.com/ 配下）。

- 単独で分量過大のページ — 監査ログ（`compute/docs/logging/audit-logging`）・OS イメージ別の詳細（`compute/docs/images/os-details`）・クライアントライブラリの使い方（`compute/docs/api/using-libraries`）・ゾーン / リージョン間の VM 移動（`instances/moving-instance-across-zones`）・Batch のストレージボリュームを使うジョブ（`batch/docs/create-run-job-storage`）・カスタムマシンタイプの作成（`instances/creating-instance-with-custom-machine-type`）・Bare Metal Solution の運用手順（`bare-metal/docs/bms-maintenance`）・確約に紐づく予約
- Compute Engine の個別手順 — VM の一括作成・公開イメージやテンプレートからの VM 作成・一時停止 / 再開・リセット・マシンタイプの変更・削除保護・起動 / 停止のスケジュール・予約の作成と消費・スナップショットの作成と復元・ディスクの作成 / サイズ変更 / 複製・ストレージプール・カスタムイメージのインポート / エクスポート・ストレージ最適化 / ネットワーク最適化マシン・CPU プラットフォーム・静的外部 IP・gVNIC・NIC の更新（VM 側ネットワーク）・ゾーン DNS・トラブルシューティング・VM 拡張・HPC・仮想ワークステーション
- Windows / SQL Server VM のガイド・OSS / ISV 固有のチュートリアル（`compute/docs/tutorials/**`）・Oracle on Compute Engine の構成。SAP on Compute Engine の構成（SAP 認定マシンタイプの一覧・SAP HANA / NetWeaver 向けの構成）は `gcp-sap` が担当し、マシンタイプ・M 系・Bare Metal Solution の一般的な説明は本スキル
- AI Hypercomputer・Cluster Toolkit・Deep Learning VM — AI Hypercomputer と Cluster Toolkit は概要各 1 件のみ `cluster-director` に収録。マシン別の VM / MIG 作成手順（A3 / A4 等）・推論 / 学習のレシピ・NCCL・Cluster Toolkit のモジュールと CLI は対象外
- legacy Cloud TPU API の作成手順・キュー型リソース（`queued-resources`）・マルチスライス・ML ツール（JAX / PyTorch / TensorFlow のチュートリアル）・ML Diagnostics
- VM Manager のパッチデプロイの作成と管理・OS ポリシーの例・legacy guest policies・Shielded VM のセキュアブート変更 / vTPM の個別手順・Batch のジョブの種類別ガイド（GPU / TPU / コンテナ / MPI）と監視・Confidential Computing の個別設定とトラブルシューティング・Oracle Database@Google Cloud の VM クラスタ / バックアップ / GoldenGate / 監視
- VPC・ファイアウォール・Cloud NAT・VPN / Interconnect・ロードバランシング・Cloud Armor の概念と手順（`gcp-networking` / `gcp-load-balancing` / `gcp-security`。コマンド・メソッド・ロールのみ本スキルに機械生成で収録）
- VMware Engine（`gcp-vmware-engine`）・Migrate to Virtual Machines（`gcp-hybrid-migration`）
- リリースノート・料金（上記 URL の導線のみ）・SLA
