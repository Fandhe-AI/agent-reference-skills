# gcp-compute: 鮮度・ライセンス・既知の制約

SKILL.md から分けた節。原文のまま置いている。

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-17（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分）、gcloud 593.0.0 / 596.0.1
- 2026-12-24 に再取得したガイドは、各ページの Source 行に日付を記載
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため（分割ページの 3 件は、差分が無くても gcloud 596.0.1 と表記）、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0（`baremetalsolution` / `osconfig` / `tpu`）と v2.204.1（`batch` / `compute` / `hypercomputecluster` / `oracledatabase`）、IAM の取得日 2026-11-14（`autoscaling` / `baremetalsolution` / `confidentialcomputing` / `oci`）と 2026-12-23（`batch` / `compute` / `hypercomputecluster` / `oracledatabase` / `osconfig` / `tpu`）が混在する
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM reference / Discovery）。他の 22 カテゴリは公式ガイド由来の手書き
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）。公式の例の一部は訂正・補完してあり、該当箇所は `Adapted (not in the official docs)` の行と各ページの Notes に記している
- 非推奨・サポート終了（日付は references の記載どおり。一覧は `compute-overview/deprecations.md`）:
  - CSEK（顧客指定の暗号鍵）— 日付が 2 ページで異なる。一覧表（`compute-overview/deprecations.md`）は 2026-06-15 に非推奨、2027-06-16 にシャットダウン。告知ページ（`compute-security/csek-deprecation-in-compute-engine.md`）は 2026-07-20 以降は CSEK で暗号化できず、2027-07-20 に削除。新規リソースでは CSEK を使わない。移行先は CMEK
  - NVIDIA T4 / P4 — 2026-08-01 に非推奨、2027-08-01 にシャットダウン（一覧表）。NVIDIA P100 は 2025-09-15 に非推奨、2026-09-15 にシャットダウン（取得日時点で終了済み）
  - preemptible VM — Spot VM が後継（`compute-capacity/spot.md`）
  - legacy Cloud TPU API（`gcloud compute tpus`・`Node` / `QueuedResource`）— 開発は活発ではなく、バグ修正とセキュリティ更新のみ。TPU7x（Ironwood）以降は Compute Engine または GKE 経由のみ。シャットダウン日は原文に無い（`cloud-tpu/tpus-in-compute-engine.md`）。新規は Compute Engine の TPU を使う
  - コンテナー起動エージェント（`gcloud compute instances create-with-container` / `instance-templates create-with-container`）— 2025-07-21 に非推奨、2026-07-31 にシャットダウン（一覧表。取得日時点で終了済み）。手順ページは収録していない
  - OS Login の POSIX グループ — 2024-09-26 に非推奨、2025-09-26 にシャットダウン。グローバルシリアルコンソールゲートウェイは 2025-04-30 に停止（一覧表）
- Bare Metal Solution は終了告知なし（収録ページに終了の記述を確認していない）。通常の製品として収録
- OS Login・IAP TCP 転送・CMEK（ディスク暗号化の比較）・MIG のオートスケーラーの LB 処理能力シグナルは、他スキルの領域に接するページを VM 側の手順として収録している
- `general-purpose-machines` と `accelerator-optimized-machines` は分量が大きい（`compute-machine-families` の 2 ページ）。必要な節を grep で絞って読む
- Compute Engine は機能・マシンシリーズ・リージョンごとに可用性が異なる。各ページの前提を確認してから当てはめる
- Compute Engine は頻繁に更新される。新しいフラグ・マシンシリーズは `gcloud help` と公式 reference で確認する
