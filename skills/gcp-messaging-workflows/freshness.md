# gcp-messaging-workflows: 鮮度・ライセンス・既知の制約

SKILL.md から分けた節。

## 鮮度・ライセンス・既知の制約

- 取得日: 2026-11-18（ガイド。`docs.cloud.google.com/<path>.md.txt` の Markdown twin。URL に版が無いため取得日で pin）、2026-11-14 / 2026-12-01 / 2026-12-23（機械生成分）、gcloud 593.0.0 / 596.0.1
- 機械生成ページの版: 各ページの版表記（gcloud の版・Discovery のタグ・取得日）は、そのページの内容の取得元にした公式の版（版の無いものは取得日）を示す。新しい版（版の無いものは再取得した内容）と差分が無かったページは元の表記のままにしているため、gcloud 593.0.0 と 596.0.1（`eventarc message-buses` / `eventarc triggers`）、google-api-python-client v2.202.0（`pubsublite` / `eventarc` / `workflows` / `workflowexecutions`）と v2.204.1（`pubsub` / `managedkafka`）、IAM の取得日 2026-11-14 と 2026-12-23（`pubsub`）が混在する
- 最新版との照合: 2026-12-26 に製品のリリースノート、gcloud 596.0.2 のリリースノート、Discovery（`google-api-python-client` の最新タグ v2.204.1）、IAM roles-permissions の再取得を確認し、反映すべき差分なし（手書きガイドの本文と gcloud help は未照合。ページの版表記は取得元のまま）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（https://developers.google.com/site-policies）
- `references/gcloud/` `references/iam/` `references/rest/` `references/rest-schemas/` は機械生成（gcloud 593.0.0 / 596.0.1 の help / IAM roles-permissions reference / `google-api-python-client` 同梱の Discovery document）。他の 22 カテゴリは公式ガイド由来の手書き
- gcloud は GA コマンドが gcloud help の verbatim、alpha / beta は NAME と SYNOPSIS（GA 版の無いコマンドは EXAMPLES も）。`managed-kafka schema-registries` は beta / alpha のみ
- 一部の公式の例は安全性・正しさのために修正した。該当箇所はコードブロック直前に `Adapted (not in the official docs)` の行を置き、`## Notes` に理由を残す。公式の誤りを直したものは Notes に `Corrected from the official docs` と記す（例: `workflows-concepts-executions/creating-updating-workflow.md` の `executionHistoryLevel` の値）
- 削除は元に戻せない操作を含む（例: ワークフローの削除は実行も削除し、実行中のものを取り消す）。該当ページの Notes に注意を記載しているため、使い捨てのプロジェクトで先に試す
- 非推奨・終了（references で確認したもの）:
  - Pub/Sub Lite は非推奨で、2027-01-31 に停止する。2024-09-24 以降は新規顧客が利用不可。2025-04-15〜2025-07-15 の 90 日間に使っていないプロジェクトは 2025-07-15 から利用不可（`pubsub-concepts/pubsub-lite-deprecation.md`）。移行先は Pub/Sub と Managed Service for Apache Kafka
  - Cloud IoT Core は 2023-08-16 に終了し、Cloud IoT イベントはその時点で非推奨（`eventarc-concepts/event-types.md`）
- `gcloud workflows deploy` の `--kms-key` は 593.0.0 / 596.0.1 の help に載らない（引数としては定義されている）。公式ガイドの記述どおり収録している
- 新しいフラグ・機能は `gcloud help` と公式 reference で確認する
