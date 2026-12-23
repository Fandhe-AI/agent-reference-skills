---
name: firebase-engage
description: >
  Firebase の通知・設定・分析・監視（Web / Node.js / REST）。Cloud Messaging（FCM）プッシュ通知の getMessaging、onMessage、onBackgroundMessage、topic、TTL、優先度、クォータ、FID、登録トークン。Remote Config（fetchAndActivate、条件式、ロールアウト、パーソナライズ）。Crashlytics（recordError、ソースマップ、MCP、BigQuery、Cloud Logging）。Google Analytics（logEvent、DebugView）。Performance Monitoring（trace、Core Web Vitals）。App Distribution、A/B Testing、In-App Messaging、Test Lab、AdMob。
user-invocable: false
---

# firebase-engage

Firebase の配信・分析・品質系のリファレンス。収録は Cloud Messaging（FCM）、Remote Config、Crashlytics、Analytics、Performance Monitoring、App Distribution、A/B Testing、In-App Messaging、Test Lab、AdMob 連携。対象言語は Web（JavaScript / TypeScript）と Node.js、および言語に依存しない内容（REST・コンソール・運用）。参照本文は英語。

## 対象バージョンと取得日

| パッケージ | 版 |
| --- | --- |
| `firebase` | 13.5.1 |
| `firebase-admin` | 14.7.0 |
| `firebase-functions` | 7.4.1 |
| `firebase-tools` | 16.0.1 |

公式ページの取得日は 2026-12-23。公式の誤りを直した箇所は各ページの `## Notes` に英語で記載。`AndroidConfigV2` と Remote Config のサーバーテンプレート、Crashlytics の Web 対応は preview、Performance Monitoring の Web SDK は beta。Test Lab は 2027-09-30 に終了予定。

## 出典とライセンス

- 出典: [Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging)、[Firebase Remote Config](https://firebase.google.com/docs/remote-config)、[Firebase Crashlytics](https://firebase.google.com/docs/crashlytics)、[Google Analytics](https://firebase.google.com/docs/analytics)、[Performance Monitoring](https://firebase.google.com/docs/perf-mon)、[App Distribution](https://firebase.google.com/docs/app-distribution)、[A/B Testing](https://firebase.google.com/docs/ab-testing)、[In-App Messaging](https://firebase.google.com/docs/in-app-messaging)、[Test Lab](https://firebase.google.com/docs/test-lab)、[AdMob](https://firebase.google.com/docs/admob)、[Developer Device Platform](https://docs.cloud.google.com/developer-device-platform/device-run/migrate)、[functions-samples](https://github.com/firebase/functions-samples)（各ページの frontmatter と `## Notes` に URL）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（[Google Developers Site Policies](https://developers.google.com/terms/site-policies)）
- 改変あり: 抜粋・再構成・訂正を加えている。公式と異なるコードは `Adapted (not in the official docs):` 行、別ページから借りたコードは `Snippet taken from` 行を直前に置く

## 収録範囲外

- iOS・Android・Flutter・Unity・C++ の専用ページと言語タブ、Java・Python・Go・C# の例、SDK API リファレンス（モバイル専用の機能でも、コンソール操作、REST、BigQuery、CLI、サーバー側の配信オプションは収録）
- モバイルアプリに組み込む実装コード（In-App Messaging、App Distribution SDK、AdMob。機能の概要とコンソール操作は収録し、コードは各ページから公式へ誘導）
- モバイル専用の広告収益計測（`ad_impression`）のネイティブコード（概要は `measure-ecommerce`、コードは公式の [measure-ad-revenue](https://firebase.google.com/docs/analytics/measure-ad-revenue)）、ネイティブ側の WebView ブリッジのコード
- iOS・Android・Flutter・Unity 向け Crashlytics の導入手順（公式の [get started](https://firebase.google.com/docs/crashlytics/get-started)）

## 他スキルとの使い分け

- `firebase-hosting-functions` — Cloud Functions for Firebase の実装（送信元、Remote Config、Crashlytics、Analytics などのトリガー）
- `firebase-auth-ai` — Firebase Authentication、Firebase AI Logic
- `firebase-data` — Cloud Firestore などへの登録情報の保存
- `gcp-security` — IAM の本体

## ディレクトリ構成

```text
skills/firebase-engage/
  SKILL.md
  references/
    cloud-messaging/   # README.md（索引）+ 34 ページ
    remote-config/     # README.md（索引）+ 39 ページ
    crashlytics/       # README.md（索引）+ 24 ページ
    analytics/         # README.md（索引）+ 10 ページ
    perf-mon/          # README.md（索引）+ 14 ページ
    app-distribution/  # README.md（索引）+ 6 ページ
    ab-testing/        # README.md（索引）+ 5 ページ
    in-app-messaging/  # README.md（索引）+ 2 ページ
    test-lab/          # README.md（索引）+ 5 ページ
    admob/             # README.md（索引）+ 1 ページ
  samples/             # README.md（索引）+ 4 ページ
  scripts/             # README.md（索引）+ 5 ページ
```

## 探索手順

1. 下の表でページを選ぶ。迷う場合はカテゴリの README.md（索引）を読む。複数の手順をつないだ例は `samples/`、コマンドだけなら `scripts/`
2. 該当ページの `## Signature / Usage` のコードを確認し、`## Notes` の訂正と注意を読む

## タスク → カテゴリ マッピング

| タスク | カテゴリ（索引） | ページ（カテゴリのディレクトリ内） |
| --- | --- | --- |
| 概要・構成・サーバー準備 | [cloud-messaging](references/cloud-messaging/README.md) | `overview`、`fcm-architecture`、`server-environment` |
| Web の導入と受信 | [cloud-messaging](references/cloud-messaging/README.md) | `web-get-started`、`web-receive-messages` |
| FID・登録トークンの管理 | [cloud-messaging](references/cloud-messaging/README.md) | `manage-tokens`、`migrate-tokens-to-fids` |
| サーバー・コンソールからの送信 | [cloud-messaging](references/cloud-messaging/README.md) | `send-admin-sdk`、`send-v1-api`、`send-v2-api`、`send-firebase-console` |
| 送信エラー | [cloud-messaging](references/cloud-messaging/README.md) | `error-codes`、`troubleshooting` |
| topic 配信 | [cloud-messaging](references/cloud-messaging/README.md) | `topic-messaging`、`manage-topic-subscriptions`、`send-topic-messages` |
| デバイスグループ（廃止予定）と移行 | [cloud-messaging](references/cloud-messaging/README.md) | `device-group`、`migrate-off-device-groups` |
| メッセージ種別・優先度・TTL・折りたたみ | [cloud-messaging](references/cloud-messaging/README.md) | `customize-messages-set-message-type`、`customize-messages-setting-message-priority`、`customize-messages-setting-message-lifespan`、`customize-messages-collapsible-message-types`、`android-message-priority` |
| プラットフォーム別指定・多言語化・Live Activity・暗号化 | [cloud-messaging](references/cloud-messaging/README.md) | `customize-messages-cross-platform`、`customize-messages-localize-messages`、`customize-messages-live-activity`、`encryption` |
| クォータ・大量送信 | [cloud-messaging](references/cloud-messaging/README.md) | `throttling-and-quotas`、`scale-fcm` |
| 到達状況の分析 | [cloud-messaging](references/cloud-messaging/README.md) | `understand-delivery`、`fcm-bigquery-ai` |
| ネットワーク・権限・監査 | [cloud-messaging](references/cloud-messaging/README.md) | `network-configuration`、`control-access`、`cloud-audit-logs` |
| Remote Config の概要・導入 | [remote-config](references/remote-config/README.md) | `overview`、`get-started`、`web-get-started` |
| 値の取得時期・リアルタイム更新 | [remote-config](references/remote-config/README.md) | `loading`、`web-real-time`、`real-time-best-practices`、`optimization-best-practices` |
| パラメータ・条件式・Analytics によるターゲティング | [remote-config](references/remote-config/README.md) | `parameters`、`parameters-client`、`parameters-server`、`condition-reference`、`config-analytics` |
| テンプレートの取得・公開・ロールバック（Admin SDK・REST・CLI） | [remote-config](references/remote-config/README.md) | `templates`、`templates-client`、`templates-server`、`automate-rc`、`extend-with-functions` |
| サーバー（Node.js）での評価、Gemini の設定 | [remote-config](references/remote-config/README.md) | `server`、`solution-server`、`solutions-rc-for-ai-logic` |
| 段階的リリース | [remote-config](references/remote-config/README.md) | `rollouts`、`rollouts-about`、`rollouts-get-started`、`use-cases-percentage-rollouts` |
| パーソナライズ（iOS・Android など。Web は対象外） | [remote-config](references/remote-config/README.md) | `personalization`、`personalization-about`、`personalization-get-started`、`personalization-use-cases`、`personalization-bigquery` |
| 用途別の設定例 | [remote-config](references/remote-config/README.md) | `use-cases`、`use-cases-promo-banners`、`use-cases-first-time-app-use`、`use-cases-limited-testing-group`、`use-cases-json-configurations`、`use-cases-slack-email-updates`、`use-cases-minimum-version` |
| 上限・料金・FAQ | [remote-config](references/remote-config/README.md) | `quotas-limits`、`pricing`、`faq-and-troubleshooting` |
| Crashlytics の概要、Web への導入、動作確認 | [crashlytics](references/crashlytics/README.md) | `overview`、`web-get-started`、`web-test-implementation`、`customize-crash-reports` |
| ソースマップのアップロードと非公開化 | [crashlytics](references/crashlytics/README.md) | `web-get-deobfuscated-reports` |
| Crashlytics のアラート（メール、Cloud Functions、Cloud Monitoring） | [crashlytics](references/crashlytics/README.md) | `alerts`、`alerts-advanced`、`cloud-logging-custom-alerts` |
| AI による調査（コンソール、MCP） | [crashlytics](references/crashlytics/README.md) | `ai-assistance`、`ai-assistance-mcp` |
| Crashlytics データの BigQuery 分析（モバイル） | [crashlytics](references/crashlytics/README.md) | `export-data-to-cloud`、`bigquery-export`、`bigquery-dataset-schema`、`bigquery-run-queries`、`bigquery-custom-dashboards` |
| Crashlytics のログ検索・指標・ダッシュボード | [crashlytics](references/crashlytics/README.md) | `cloud-logging-export`、`cloud-logging-schema`、`cloud-logging-filtering-and-log-based-metrics`、`cloud-logging-custom-dashboards` |
| クラッシュフリー率、ANR、OOM、トラブル対応 | [crashlytics](references/crashlytics/README.md) | `crash-free-metrics`、`debug-anr-errors`、`debug-oom-and-memory-limiter-errors`、`troubleshooting` |
| Web の Crashlytics のサンプリング・収集停止・強制送信 | [crashlytics](references/crashlytics/README.md) | `web-customize-crash-reports` |
| Analytics の概要、Web への導入、プロパティの扱い | [analytics](references/analytics/README.md) | `overview`、`web-get-started` |
| イベント・ユーザープロパティ・ユーザー ID・画面表示の記録 | [analytics](references/analytics/README.md) | `web-events`、`web-user-properties`、`userid`、`screenviews` |
| EC・広告収益の計測 | [analytics](references/analytics/README.md) | `measure-ecommerce` |
| Analytics のデバッグとエラーコード | [analytics](references/analytics/README.md) | `debugview` |
| WebView・Cloud Functions との連携 | [analytics](references/analytics/README.md) | `webview`、`extend-with-functions` |
| Performance Monitoring の導入・停止・トラブル対応 | [perf-mon](references/perf-mon/README.md) | `overview`、`get-started-web`、`disable-sdk`、`troubleshooting` |
| ページ読み込み・通信・独自処理の計測 | [perf-mon](references/perf-mon/README.md) | `page-load-traces`、`network-traces`、`custom-url-patterns`、`custom-code-traces`、`attributes` |
| 性能データの確認・アラート | [perf-mon](references/perf-mon/README.md) | `console`、`alerts` |
| モバイルの性能トレースと BigQuery | [perf-mon](references/perf-mon/README.md) | `app-start-foreground-background-traces`、`screen-traces`、`bigquery-export` |
| App Distribution でのビルド配布とテスター・端末の管理 | [app-distribution](references/app-distribution/README.md) | `overview`、`add-remove-testers`、`import-testers-csv-files`、`register-additional-devices` |
| テスターのフィードバック、アプリ内の更新通知、配布のトラブル対応 | [app-distribution](references/app-distribution/README.md) | `collect-feedback-from-testers`、`troubleshooting` |
| A/B テストの概念・上限、Remote Config の実験 | [ab-testing](references/ab-testing/README.md) | `overview`、`abtest-config` |
| 通知・アプリ内メッセージの実験（モバイル）、結果の BigQuery 分析 | [ab-testing](references/ab-testing/README.md) | `abtest-with-console`、`abtest-inappmessaging`、`bigquery` |
| アプリ内メッセージ（モバイル専用） | [in-app-messaging](references/in-app-messaging/README.md) | `overview`、`customize-messages` |
| Test Lab の実行・料金・結果の通知 | [test-lab](references/test-lab/README.md) | `overview`、`extend-with-functions`、`game-loop`、`troubleshooting` |
| Test Lab から Developer Device Platform への移行 | [test-lab](references/test-lab/README.md) | `migrate` |
| AdMob と Firebase の連携 | [admob](references/admob/README.md) | `overview` |
| 実例（Web push、テンプレートの安全な更新、Slack・Discord への通知） | [samples](samples/README.md) | `web-push-with-fcm`、`remote-config-safe-update`、`app-distribution-device-to-discord`、`test-lab-results-to-slack` |
| コマンド集（導入、Remote Config、Crashlytics、App Distribution、Test Lab） | [scripts](scripts/README.md) | `setup`、`remote-config`、`crashlytics`、`app-distribution`、`test-lab` |
