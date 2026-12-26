# gcp-observability: 鮮度・ライセンス・既知の制約

SKILL.md から分けた節。原文のまま置いている。

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-18（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-12-24（ガイドの一部。再取得したページと範囲は各ページの Source 行か Notes に記載）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分）、gcloud 593.0.0 / 596.0.1
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM roles-permissions reference / `google-api-python-client` 同梱の Discovery document（v2.202.0、commit `ff24987` / v2.204.1、commit `e891d4c`））。他の 22 カテゴリは公式ガイド由来の手書き
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0 と v2.204.1、IAM の取得日 2026-11-14 と 2026-12-23 の表記が混在する
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）。`trace` は alpha のみ、`error-reporting` は beta のみ
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に理由を残す
- 削除・保持期間の短縮・sink / 除外フィルタは、ログを削除する・保存しなくなる操作。該当ページの Notes に注意を記載しているため、使い捨てのプロジェクトで先に試す
- 非推奨・停止（references で確認したもの）:
  - Cloud Debugger は 2022-05-16 に非推奨、2023-05-31 に停止（`observability-overview/deprecations.md`）
  - MQL は 2024-10-22 から非推奨で停止はしていない（`monitoring-promql-mql/mql-end-of-support.md`）
  - レガシー Monitoring / Logging エージェントは 2026-09-28 にサポート終了、既存のインストールは動作し続ける（`ops-agent-install-configure/legacy-agents.md`。`observability-overview/deprecations.md` の表は日付を 2 つ記載）
  - Trace の sink による span の export は 2026-02-18 に非推奨、2027-02-18 に停止（`cloud-trace/trace-export-overview.md`）
- 旧名: Stackdriver の名称は公式 URL の `stackdriver/docs/`、`roles/stackdriver.*`、IAM の "Stackdriver Trace" の記述に残り、現在の製品群は Google Cloud Observability。ガイドは log bucket の分析機能を Observability Analytics と表記し、gcloud 596.0.1 help の `--enable-analytics` 等の説明は Log Analytics と表記する（両者の関係を明記した公式の記述は未確認）
- 新しいフラグ・機能は `gcloud help` と公式 reference で確認する
