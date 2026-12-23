---
name: firebase-hosting-functions
description: >
  Cloud Functions for Firebase (2nd gen、Node.js JS/TS) と Firebase Hosting のリファレンス。firebase-functions の onCall・onRequest・onSchedule・onDocumentCreated・onValueWritten・onObjectFinalized・onMessagePublished・onTaskDispatched・beforeUserCreated、firebase.json の rewrites、defineSecret、httpsCallable、firebase deploy --only functions、エミュレーター、firebase-functions-test、1st gen からの移行。Cloud Run functions 単体は gcp-run。
user-invocable: false
---

# firebase-hosting-functions

Cloud Functions for Firebase（主に 2nd gen）のリファレンス。Firebase と Google Cloud のイベントトリガー、callable 関数、Cloud Tasks のタスクキュー関数、設定とシークレット、デプロイと管理、テスト、ログ、クォータ、Firebase Hosting の設定・配信・デプロイを扱う。対象言語は Web（JavaScript / TypeScript）と Node.js。参照本文は英語。

## 対象バージョンと取得日

| パッケージ | 版 |
| --- | --- |
| `firebase` | 13.5.1 |
| `firebase-admin` | 14.7.0 |
| `firebase-functions` | 7.4.1 |
| `firebase-tools` | 16.0.1 |

公式ページの取得日は 2026-12-23。公式の誤りを直した箇所は各ページの `## Notes` に英語で記載。

## 出典とライセンス

- 出典: [Cloud Functions for Firebase](https://firebase.google.com/docs/functions) と [Firebase Hosting](https://firebase.google.com/docs/hosting)（各ページの frontmatter と `## Notes` に URL）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（[Google Developers Site Policies](https://developers.google.com/terms/site-policies)）
- 改変あり: 抜粋・再構成・訂正を加えている。公式と異なるコードは `Adapted (not in the official docs):` 行、別ページから借りたコードは `Snippet taken from` 行を直前に置く

## 収録範囲外

- Python・Dart・モバイル SDK のタブ、1st gen 専用ページ（`functions/1st-gen`）、SDK API リファレンス
- 次の Hosting の公式ページは未収録（URL を参照）: [serverless-overview](https://firebase.google.com/docs/hosting/serverless-overview)、[test-preview-deploy](https://firebase.google.com/docs/hosting/test-preview-deploy)、[web-request-logs-and-metrics](https://firebase.google.com/docs/hosting/web-request-logs-and-metrics)、[default-site](https://firebase.google.com/docs/hosting/default-site)
- App Hosting、Emulator Suite、Firebase CLI、プロジェクト設定は未収録

## 他スキルとの使い分け

- `gcp-run` — Cloud Run と Cloud Run functions の gcloud・REST・IAM。Firebase SDK と Firebase CLI で書く関数は本スキル
- `gcp-databases-nosql` — Cloud Firestore のサーバー側管理
- `gcp-security` — Identity Platform・Secret Manager・IAM の本体
- `gcp-observability` — Cloud Audit Logs・Cloud Logging の本体
- `google-gemini-api` — Genkit などから呼ぶ Gemini モデル API
- `firebase-auth-ai` — Firebase Authentication の本体
- `gcp-storage` — Cloud Storage 本体

## ディレクトリ構成

```text
skills/firebase-hosting-functions/
  SKILL.md
  references/
    functions/   # README.md（索引）+ 41 ページ
    hosting/     # README.md（索引）+ 16 ページ
```

## 探索手順

1. 下の表でページを選ぶ。迷う場合は [references/functions/README.md](references/functions/README.md) か [references/hosting/README.md](references/hosting/README.md) を読む
2. 該当ページの `## Signature / Usage` のコードを確認し、`## Notes` の訂正と注意を読む

## タスク → カテゴリ マッピング

| タスク | カテゴリ（索引） | ページ（`references/<カテゴリ>/`） |
| --- | --- | --- |
| 概要・最初の関数 | [functions](references/functions/README.md) | `overview`、`use-cases`、`get-started`、`functions-and-firebase` |
| 1st gen との差・移行 | [functions](references/functions/README.md) | `version-comparison`、`2nd-gen-upgrade` |
| クライアントから呼ぶ関数 | [functions](references/functions/README.md) | `callable`、`callable-reference`、`oncallgenkit` |
| HTTP リクエストで呼ぶ関数 | [functions](references/functions/README.md) | `http-events` |
| 定期実行 | [functions](references/functions/README.md) | `schedule-functions` |
| Cloud Tasks で非同期実行 | [functions](references/functions/README.md) | `task-functions` |
| 終了処理・リトライ | [functions](references/functions/README.md) | `terminate-functions`、`retries` |
| Authentication のトリガー・ブロッキング関数 | [functions](references/functions/README.md) | `auth-events`、`auth-blocking-events` |
| Firestore・Realtime Database・SQL Connect のトリガー | [functions](references/functions/README.md) | `firestore-events`、`database-events`、`data-connect-events` |
| Storage・Pub/Sub・Alerts・Eventarc・Test Lab のトリガー | [functions](references/functions/README.md) | `gcp-storage-events`、`pubsub-events`、`alert-events`、`custom-events`、`test-lab-events` |
| Remote Config のトリガー | [functions](references/functions/README.md) | `rc-events` |
| TypeScript・リージョン・性能・通信 | [functions](references/functions/README.md) | `typescript`、`locations`、`tips`、`networking` |
| デプロイ・構成・依存関係・シークレット | [functions](references/functions/README.md) | `manage-functions`、`organize-functions`、`handle-dependencies`、`config-env` |
| ローカル実行・テスト | [functions](references/functions/README.md) | `local-emulator`、`local-shell`、`unit-testing` |
| ログ・エラー・クォータ・FAQ | [functions](references/functions/README.md) | `writing-and-viewing-logs`、`reporting-errors`、`quotas`、`faq-and-troubleshooting`、`cloud-audit-logs` |
| Hosting の概要・初回デプロイ | [hosting](references/hosting/README.md) | `overview`、`quickstart`、`use-cases` |
| `firebase.json` の設定 | [hosting](references/hosting/README.md) | `full-config` |
| 関数・Cloud Run による動的配信 | [hosting](references/hosting/README.md) | `functions`、`cloud-run` |
| キャッシュ | [hosting](references/hosting/README.md) | `manage-cache` |
| 多言語・地域別の配信 | [hosting](references/hosting/README.md) | `i18n-rewrites` |
| 独自ドメイン・複数サイト | [hosting](references/hosting/README.md) | `custom-domain`、`multisites` |
| チャンネル・ロールバック | [hosting](references/hosting/README.md) | `manage-hosting-resources` |
| CI・REST API でのデプロイ | [hosting](references/hosting/README.md) | `github-integration`、`api-deploy` |
| 料金・FAQ | [hosting](references/hosting/README.md) | `usage-quotas-pricing`、`faq-and-troubleshooting` |
| 予約 URL | [hosting](references/hosting/README.md) | `reserved-urls` |
