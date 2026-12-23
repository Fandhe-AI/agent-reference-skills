---
name: firebase-hosting-functions
description: >
  Cloud Functions for Firebase 2nd gen Node.js/TS、Hosting・App Hosting・Emulator Suite・CLI・プロジェクト管理（料金・IAM・API キー・Terraform）・Web/Admin SDK。onCall・onRequest・onSchedule・onDocumentCreated・onValueWritten・onObjectFinalized・onMessagePublished・onTaskDispatched・beforeUserCreated、firebase.json rewrites、defineSecret、httpsCallable、firebase init / deploy、firebase-functions-test、1st gen 移行。Cloud Run 関数→gcp-run
user-invocable: false
---

# firebase-hosting-functions

Cloud Functions for Firebase（主に 2nd gen）のリファレンス。Firebase と Google Cloud のイベントトリガー、callable 関数、Cloud Tasks のタスクキュー関数、設定とシークレット、デプロイと管理、テスト、ログ、クォータ、Firebase Hosting の設定・配信・デプロイ、Firebase App Hosting、Firebase Local Emulator Suite、Firebase CLI、Firebase プロジェクトの管理（料金プラン、IAM、環境の分離、API キー、データのエクスポート、Terraform）、Web SDK と Admin SDK の導入を扱う。対象言語は Web（JavaScript / TypeScript）と Node.js（Admin SDK の Go v4・Java v7 への移行ページのみ例外）。参照本文は英語。

## 対象バージョンと取得日

| パッケージ | 版 |
| --- | --- |
| `firebase` | 13.5.1 |
| `firebase-admin` | 14.7.0 |
| `firebase-functions` | 7.4.1 |
| `firebase-tools` | 16.0.1 |

公式ページの取得日は 2026-12-23。公式の誤りを直した箇所は各ページの `## Notes` に英語で記載。

## 出典とライセンス

- 出典: [Cloud Functions for Firebase](https://firebase.google.com/docs/functions)、[Firebase Hosting](https://firebase.google.com/docs/hosting)、[Firebase App Hosting](https://firebase.google.com/docs/app-hosting)、[Firebase Local Emulator Suite](https://firebase.google.com/docs/emulator-suite)、[Firebase CLI](https://firebase.google.com/docs/cli)、[Firebase projects](https://firebase.google.com/docs/projects/learn-more)、[Web SDK](https://firebase.google.com/docs/web/setup)、[Admin SDK](https://firebase.google.com/docs/admin/setup)（各ページの frontmatter と `## Notes` に URL）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（[Google Developers Site Policies](https://developers.google.com/terms/site-policies)）
- 改変あり: 抜粋・再構成・訂正を加えている。公式と異なるコードは `Adapted (not in the official docs):` 行か、公式の誤りを直した内容を書く `Corrected:` 行、別ページから借りたコードは `Snippet taken from` 行を直前に置く

## 収録範囲外

- Python・Dart・モバイル SDK のタブ、1st gen 専用ページ（`functions/1st-gen`）、SDK API リファレンス
- Terraform の公式サンプルのうち、App Hosting の手動ビルド・AI Logic・拡張機能（[公式ページ](https://firebase.google.com/docs/projects/terraform/get-started)を参照）

## 他スキルとの使い分け

- `gcp-run` — Cloud Run と Cloud Run functions の gcloud・REST・IAM。Firebase SDK と Firebase CLI で書く関数は本スキル
- `gcp-databases-nosql` — Cloud Firestore のサーバー側管理
- `gcp-security` — Identity Platform・Secret Manager・IAM の本体。本スキルの IAM は、Firebase のロールと権限（`roles/firebase.*` など）をプロジェクトのメンバーに付ける範囲だけ
- `gcp-observability` — Cloud Audit Logs・Cloud Logging の本体
- `google-gemini-api` — Genkit などから呼ぶ Gemini モデル API
- `firebase-auth-ai` — Firebase Authentication の本体
- `gcp-storage` — Cloud Storage 本体

## ディレクトリ構成

```text
skills/firebase-hosting-functions/
  SKILL.md
  references/
    functions/      # README.md（索引）+ 41 ページ
    hosting/        # README.md（索引）+ 20 ページ
    app-hosting/    # README.md（索引）+ 23 ページ
    emulator-suite/ # README.md（索引）+ 13 ページ
    cli/            # README.md（索引）+ 3 ページ
    projects/       # README.md（索引）+ 33 ページ
    web-setup/      # README.md（索引）+ 9 ページ
    admin-setup/    # README.md（索引）+ 3 ページ
  samples/          # README.md（索引）+ 3 件
  scripts/          # README.md（索引）+ 3 件
```

## 探索手順

1. 下の表でページを選ぶ。迷う場合はカテゴリの索引（[functions](references/functions/README.md)、[hosting](references/hosting/README.md)、[app-hosting](references/app-hosting/README.md)、[emulator-suite](references/emulator-suite/README.md)、[cli](references/cli/README.md)、[projects](references/projects/README.md)、[web-setup](references/web-setup/README.md)、[admin-setup](references/admin-setup/README.md)）を読む
2. 該当ページの `## Signature / Usage` のコードを確認し、`## Notes` の訂正と注意を読む
3. 一連の流れの実例は [samples](samples/README.md)、コマンドだけなら [scripts](scripts/README.md) を読む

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
| Hosting の概要・初回デプロイ | [hosting](references/hosting/README.md) | `overview`、`quickstart`、`use-cases`、`default-site` |
| ローカル確認・プレビュー・本番デプロイ | [hosting](references/hosting/README.md) | `test-preview-deploy` |
| `firebase.json` の設定 | [hosting](references/hosting/README.md) | `full-config` |
| 関数・Cloud Run による動的配信 | [hosting](references/hosting/README.md) | `serverless-overview`、`functions`、`cloud-run` |
| Web リクエストログ・指標 | [hosting](references/hosting/README.md) | `web-request-logs-and-metrics` |
| キャッシュ | [hosting](references/hosting/README.md) | `manage-cache` |
| 多言語・地域別の配信 | [hosting](references/hosting/README.md) | `i18n-rewrites` |
| 独自ドメイン・複数サイト | [hosting](references/hosting/README.md) | `custom-domain`、`multisites` |
| チャンネル・ロールバック | [hosting](references/hosting/README.md) | `manage-hosting-resources` |
| CI・REST API でのデプロイ | [hosting](references/hosting/README.md) | `github-integration`、`api-deploy` |
| 料金・FAQ | [hosting](references/hosting/README.md) | `usage-quotas-pricing`、`faq-and-troubleshooting` |
| 予約 URL | [hosting](references/hosting/README.md) | `reserved-urls` |
| App Hosting の概要・Hosting との比較 | [app-hosting](references/app-hosting/README.md) | `overview`、`about-app-hosting`、`product-comparison` |
| App Hosting の backend 作成・`apphosting.yaml`・対応フレームワーク | [app-hosting](references/app-hosting/README.md) | `get-started`、`configure`、`frameworks-tooling`、`monorepos` |
| App Hosting の環境別設定・SDK 自動初期化・VPC | [app-hosting](references/app-hosting/README.md) | `multiple-environments`、`firebase-sdks`、`vpc-network` |
| App Hosting のビルド・ロールアウト・ロールバック・ソースからのデプロイ | [app-hosting](references/app-hosting/README.md) | `build`、`rollouts`、`alt-deploy` |
| App Hosting の独自ドメイン・キャッシュ・画像 | [app-hosting](references/app-hosting/README.md) | `custom-domain`、`optimize-cache`、`configure-server-caching`、`optimize-image-loading` |
| App Hosting のログ・監査・ルート監視 | [app-hosting](references/app-hosting/README.md) | `logging`、`cloud-audit-logs`、`monitor-routes` |
| App Hosting の料金・FAQ | [app-hosting](references/app-hosting/README.md) | `costs`、`troubleshooting` |
| App Hosting のエミュレーター | [app-hosting](references/app-hosting/README.md) | `emulate` |
| エミュレーターの導入・起動・CI | [emulator-suite](references/emulator-suite/README.md) | `overview`、`install_and_configure` |
| アプリとエミュレーターの接続 | [emulator-suite](references/emulator-suite/README.md) | `connect_and_prototype`、`connect_auth`、`connect_firestore`、`connect_functions`、`connect_rtdb`、`connect_storage` |
| Hosting・App Hosting のエミュレーター | [emulator-suite](references/emulator-suite/README.md) | `use_hosting`、`use_app_hosting` |
| 拡張機能のエミュレーター・ログ検索・FAQ | [emulator-suite](references/emulator-suite/README.md) | `use_extensions`、`emulator-suite-ui-query-logs`、`faq-and-troubleshooting` |
| Firebase CLI の導入・認証・`firebase.json`・プロジェクトの切り替え | [cli](references/cli/README.md) | `overview` |
| Firebase CLI のコマンド一覧・破壊的なコマンド | [cli](references/cli/README.md) | `commands` |
| デプロイターゲット（Hosting・Storage・Realtime Database） | [cli](references/cli/README.md) | `targets` |
| 料金プラン・予算・想定外の請求の防止 | [projects](references/projects/README.md) | `billing-firebase-pricing-plans`、`billing-avoid-surprise-bills`、`billing-budget-alerts`、`billing-spend-caps`、`billing-advanced-billing-alerts-logic` |
| プロジェクトの IAM ロール・権限 | [projects](references/projects/README.md) | `iam-overview`、`iam-roles`、`iam-roles-basic`、`iam-roles-predefined`、`iam-roles-predefined-all-products`、`iam-roles-predefined-category`、`iam-roles-predefined-product`、`iam-roles-custom`、`iam-permissions` |
| 開発・検証・本番環境の分離、複数プロジェクト | [projects](references/projects/README.md) | `dev-workflows-overview-environments`、`dev-workflows-general-best-practices`、`dev-workflows-general-security-guidelines`、`multiprojects` |
| 既存の Google Cloud プロジェクトへの Firebase 追加・Management REST API | [projects](references/projects/README.md) | `use-firebase-with-existing-cloud-project`、`api-workflow_set-up-and-manage-project` |
| API キーの制限・インストール ID（FID） | [projects](references/projects/README.md) | `api-keys`、`manage-installations` |
| ロケーションの選択 | [projects](references/projects/README.md) | `locations` |
| Cloud Logging・BigQuery へのエクスポート、セグメントのインポート | [projects](references/projects/README.md) | `cloud-logging-export`、`bigquery-export`、`import-segments` |
| プロジェクトの基本・識別子・上限、サービスアカウント | [projects](references/projects/README.md) | `learn-more`、`service-accounts` |
| Terraform・Application Design Center での構築 | [projects](references/projects/README.md) | `terraform-get-started-1`、`terraform-get-started-2`、`terraform-get-started-3`、`adc-get-started` |
| Firebase Management の監査ログ | [projects](references/projects/README.md) | `cloud-audit-logs` |
| Web SDK の導入・CDN・バンドラー・対応環境・CSP | [web-setup](references/web-setup/README.md) | `setup`、`learn-more`、`alt-setup`、`module-bundling`、`environments-js-sdk`、`pwa` |
| modular API への移行・Web SDK のトラブル対応 | [web-setup](references/web-setup/README.md) | `modular-upgrade`、`best-practices` |
| SSR（`FirebaseServerApp`） | [web-setup](references/web-setup/README.md) | `ssr-apps` |
| Admin SDK の導入・認証情報・Go / Java の移行 | [admin-setup](references/admin-setup/README.md) | `setup`、`migrate-go-v4`、`migrate-java-v7` |
| 実例（callable、Hosting の rewrite、エミュレーターでのテスト） | [samples](samples/README.md) | `callable-with-auth`、`hosting-rewrite-to-function`、`firestore-trigger-with-emulator`（`samples/`） |
| 導入・エミュレーター・デプロイのコマンド | [scripts](scripts/README.md) | `setup`、`emulators`、`deploy`（`scripts/`） |
