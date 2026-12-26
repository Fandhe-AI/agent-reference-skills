# gcp-run: 鮮度・ライセンス・既知の制約

SKILL.md から分けた節。原文のまま置いている。「上記 21 カテゴリ」は layout.md のツリーにある手書きのカテゴリを指す。

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-15 / 2026-12-24（ガイド。ページごとの取得日は各ページの Source 行）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分）、gcloud 593.0.0 / 596.0.1
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM reference / Discovery、取得 2026-11-14 / 2026-12-01 / 2026-12-23）。上記 21 カテゴリは公式ガイド由来の手書き
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1、google-api-python-client v2.202.0（`appengine` / `cloudfunctions` / `cloudscheduler` / `cloudtasks`）と v2.204.1（`run` / `workstations`）、IAM の取得日 2026-11-14 と 2026-12-23（`appengine` / `run`）が混在する
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME + SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）。`gcloud run instances` は alpha / beta のみ、`gcloud tasks` の pull-task 系コマンドは alpha のみ
- 料金ページは Markdown 取得ができないため未収録。公式料金ページを確認する — Cloud Run / Cloud Run functions: https://cloud.google.com/run/pricing 、App Engine: https://cloud.google.com/appengine/pricing 、Cloud Scheduler: https://cloud.google.com/scheduler/pricing 、Cloud Tasks: https://cloud.google.com/tasks/pricing 、Cloud Workstations: https://cloud.google.com/workstations/pricing
- Cloud Run functions は旧 Cloud Functions（2nd gen）の改称で、Cloud Run functions (1st gen) が旧 Cloud Functions (1st gen)。1st gen は `cloud-functions-1st-gen/` に分離して収録
- App Engine はレガシー扱いで、概要・環境比較・`app.yaml`・ランタイムサポート・standard のクォータ・Cloud Run への移行に絞って収録
- リリースノート（Cloud Run / Cloud Functions / App Engine / Cloud Tasks / Cloud Scheduler / Cloud Workstations）は未収録
- Cloud Run の Preview 機能（カスタムドメインのドメインマッピング、`gcloud beta app migrate-to-run`、worker pools の CPU autoscaling、fractional GPU、Static ランタイムなど）は各ページの記載に従い、GA と区別して扱う
- gcloud は頻繁に更新される。新しいバージョンのフラグは `gcloud help` と公式 reference で確認する
