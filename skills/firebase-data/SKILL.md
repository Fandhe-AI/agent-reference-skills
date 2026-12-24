---
name: firebase-data
description: >
  Firebase Firestore・Realtime Database(RTDB)・Cloud Storage・SQL Connect(Data Connect)・Security Rules。Web SDK(modular)、Admin SDK(Node.js)、REST、CLI。
  setDoc/getDocs/onSnapshot/where/runTransaction、onValue/push/onDisconnect/.indexOn、uploadBytes、GraphQL、
  match/allow/request.auth、エミュレータテスト(rules-unit-testing)、Cloud Functions トリガー(onDocumentWritten/onValueWritten)、
  インデックス、料金と制限、集計、プレゼンス、ベクトル検索(findNearest)。
user-invocable: false
---

# firebase-data

Firebase のデータ系を Firebase SDK / CLI から使うためのリファレンス。収録は Cloud Firestore、Realtime Database、Cloud Storage、SQL Connect、Security Rules。対象は Web(JS/TS)・Node.js と言語に依存しない内容。

## ディレクトリ構成

```text
references/
  firestore/
    README.md                         索引
    overview.md / client-libraries.md / data-model.md
    manage-data-add-data.md / manage-data-delete-data.md / manage-data-transactions.md / manage-data-enable-offline.md
    query-data-get-data.md / query-data-listen.md / query-data-queries.md / query-data-order-limit-data.md
    query-data-query-cursors.md / query-data-aggregation-queries.md / query-data-index-overview.md
    pricing.md / security-insecure-rules.md / security-test-rules-emulator.md
    solutions-aggregation.md / solutions-counters.md / solutions-generative-ai-index.md / solutions-presence.md
    extend-with-functions.md / extend-with-functions-2nd-gen.md
    quickstart.md / using-console.md / standard-edition.md / rtdb-vs-firestore.md / real-time_queries_at_scale.md
    query-data-configure-indexes-json.md / vector-search.md
    solutions.md / solutions-delete-collections.md / solutions-firestore-lite.md / solutions-geoqueries.md
    solutions-role-based-access.md / solutions-shard-timestamp.md
  database/
    README.md                         索引
    overview.md / web-start.md / web-structure-data.md / web-read-and-write.md / web-lists-of-data.md / web-offline-capabilities.md
    admin-start.md / admin-save-data.md / admin-retrieve-data.md
    rest-start.md / rest-auth.md / rest-save-data.md / rest-retrieve-data.md / rest-app-management.md
    security.md / security-core-syntax.md / security-rules-conditions.md / security-indexing-data.md
    usage-limits.md / usage-billing.md / usage-optimize.md / usage-monitor-usage.md / usage-profile.md / usage-sharding.md
    extend-with-functions.md / backups.md / security-regex.md / cloud-audit-logs.md / faq-and-troubleshooting.md
  storage/
    README.md                         索引
    overview.md / web-start.md / web-create-reference.md / web-upload-files.md / web-download-files.md / web-list-files.md
    web-file-metadata.md / web-delete-files.md / web-handle-errors.md / admin-start.md
    security.md / security-core-syntax.md / security-rules-conditions.md
    gcp-integration.md / monitor-storage.md / extend-with-functions.md / custom-constraints.md / faq-and-troubleshooting.md
  sql-connect/
    README.md                         索引
    overview.md / quickstart.md / schemas-guide.md / queries-guide-1.md / queries-guide-2.md / mutations-guide.md / native-sql.md
    web-sdk.md / realtime.md / admin-sdk.md / data-seeding-bulk-operations.md
    authorization-and-security.md / cel-reference.md / iam-configuration.md / cloud-audit-logs.md
    solutions-full-text-search.md / solutions-vector-similarity-search.md / custom-resolvers.md / extend-data-connect-with-functions.md
    configuration-reference.md / cli-reference.md / data-connect-emulator-suite.md / manage-schemas-and-connectors.md
    manage-services-and-databases.md / indexing.md / troubleshooting.md / pricing.md / ai-assistance.md
  rules/
    README.md                         索引
    overview.md / get-started.md / basics.md / rules-language.md / rules-behavior.md / rules-and-auth.md
    data-validation.md / insecure-rules.md / manage-deploy.md / simulator.md
    emulator-setup.md / unit-tests.md / emulator-reports.md / cloud-audit-logs.md
  rules-reference/
    README.md                         索引
    rules.md / firestore.md / boolean.md / number.md / string.md / bytes.md / list.md / set.md / map.md / map-diff.md
    path.md / duration.md / timestamp.md / latlng.md / math.md / hashing.md / debug.md
    rest.md / rest-projects-releases.md / rest-projects-rulesets.md / rest-projects-test.md
samples/
  README.md                           索引
  firestore-owner-data.md / rules-unit-test.md / storage-user-upload.md / rtdb-presence.md / sql-connect-reviews.md
scripts/
  README.md                           索引
  setup.md / emulator.md / deploy.md / operations.md
```

## 探索手順

1. 下のマッピング表でタスクに合うページを選ぶ。
2. 迷うときはカテゴリの索引表（`references/<カテゴリ>/README.md`）を読む。
3. 該当ページだけを読み、版や制限値は各ページの `## Notes` を確認する。

## タスク → カテゴリ → README

| タスク | カテゴリ | 参照 |
| --- | --- | --- |
| 概要・SDK 選択・データモデル | firestore | [README](references/firestore/README.md)（overview / client-libraries / data-model） |
| 書き込み・削除・トランザクション・オフライン | firestore | [README](references/firestore/README.md)（manage-data-*） |
| 取得・リアルタイム購読・クエリ・ページング・集計 | firestore | [README](references/firestore/README.md)（query-data-*） |
| インデックス・料金 | firestore | [README](references/firestore/README.md)（query-data-index-overview / pricing） |
| Security Rules の見直し・テスト | firestore | [README](references/firestore/README.md)（security-*） |
| Cloud Functions トリガー | firestore | [README](references/firestore/README.md)（extend-with-functions*） |
| 集計・カウンター・プレゼンス・生成 AI | firestore | [README](references/firestore/README.md)（solutions / solutions-*） |
| クイックスタート・コンソール・DB 選択 | firestore | [README](references/firestore/README.md)（quickstart / using-console / standard-edition / rtdb-vs-firestore） |
| 規模拡大・シャーディング・コレクション削除 | firestore | [README](references/firestore/README.md)（real-time_queries_at_scale / solutions-shard-timestamp / solutions-delete-collections） |
| 位置検索・ベクトル検索・Firestore Lite・ロール認可 | firestore | [README](references/firestore/README.md)（solutions-geoqueries / vector-search / solutions-firestore-lite / solutions-role-based-access） |
| インデックス JSON | firestore | [README](references/firestore/README.md)（query-data-configure-indexes-json） |
| RTDB の概要・データ構造・Firestore との比較 | database | [README](references/database/README.md)（overview / web-structure-data）、比較は [rtdb-vs-firestore](references/firestore/rtdb-vs-firestore.md) |
| RTDB の読み書き・リスト・切断時処理(Web) | database | [README](references/database/README.md)（web-*） |
| RTDB をサーバーから操作(Admin SDK / REST) | database | [README](references/database/README.md)（`admin-*` / `rest-*`） |
| RTDB の Security Rules・索引 | database | [README](references/database/README.md)（security*） |
| RTDB の制限・料金・監視・分割・バックアップ | database | [README](references/database/README.md)（`usage-*` / backups） |
| RTDB の Cloud Functions トリガー | database | [README](references/database/README.md)（extend-with-functions） |
| RTDB の FAQ・監査ログ | database | [README](references/database/README.md)（faq-and-troubleshooting / cloud-audit-logs） |
| Storage の概要・バケット名・ロケーション・無料枠 | storage | [README](references/storage/README.md)（overview） |
| ファイルのアップロード・取得・一覧・削除(Web) | storage | [README](references/storage/README.md)（`web-*`） |
| バケットをサーバーや gcloud から操作・自動削除・版管理 | storage | [README](references/storage/README.md)（admin-start / gcp-integration） |
| Storage の Security Rules | storage | [README](references/storage/README.md)（`security*`） |
| Storage の Cloud Functions トリガー | storage | [README](references/storage/README.md)（extend-with-functions） |
| Storage の監視・組織ポリシー・Blaze 必須化とエラー | storage | [README](references/storage/README.md)（monitor-storage / custom-constraints / faq-and-troubleshooting） |
| SQL Connect の概要・始め方・設定ファイル | sql-connect | [README](references/sql-connect/README.md)（overview / quickstart / configuration-reference） |
| SQL Connect のスキーマ・クエリ・ミューテーション | sql-connect | [README](references/sql-connect/README.md)（schemas-guide / `queries-guide-*` / mutations-guide / native-sql / indexing） |
| SQL Connect を Web アプリから使う・リアルタイム更新 | sql-connect | [README](references/sql-connect/README.md)（web-sdk / realtime） |
| SQL Connect の全文検索・ベクトル検索 | sql-connect | [README](references/sql-connect/README.md)（`solutions-*`） |
| SQL Connect を Cloud Functions で拡張 | sql-connect | [README](references/sql-connect/README.md)（custom-resolvers / extend-data-connect-with-functions） |
| SQL Connect の配備・移行・CLI・エミュレータ | sql-connect | [README](references/sql-connect/README.md)（manage-schemas-and-connectors / cli-reference / data-connect-emulator-suite） |
| SQL Connect のエラー対処 | sql-connect | [README](references/sql-connect/README.md)（troubleshooting） |
| SQL Connect の Cloud SQL・IAM・料金・監査ログ | sql-connect | [README](references/sql-connect/README.md)（manage-services-and-databases / iam-configuration / pricing / cloud-audit-logs） |
| SQL Connect の認可と式 | sql-connect | [README](references/sql-connect/README.md)（authorization-and-security / cel-reference） |
| SQL Connect をサーバーから操作 | sql-connect | [README](references/sql-connect/README.md)（admin-sdk / data-seeding-bulk-operations） |
| SQL Connect の AI 支援（Gemini・MCP サーバー・エージェントスキル） | sql-connect | [README](references/sql-connect/README.md)（ai-assistance） |
| Rules の言語と挙動・基本形 | rules | [README](references/rules/README.md)（overview / rules-language / rules-behavior / basics） |
| 認証連携・データ検証・危険な設定 | rules | [README](references/rules/README.md)（rules-and-auth / data-validation / insecure-rules） |
| Rules の管理とデプロイ | rules | [README](references/rules/README.md)（get-started / manage-deploy） |
| Rules の監査ログ | rules | [README](references/rules/README.md)（cloud-audit-logs） |
| Rules のテストとレポート | rules | [README](references/rules/README.md)（simulator / emulator-setup / unit-tests / emulator-reports） |
| Rules の型・関数（String / List / Map / `get()` など） | rules-reference | [README](references/rules-reference/README.md)（rules / firestore / string / map-diff） |
| Rules の REST API | rules-reference | [README](references/rules-reference/README.md)（`rest*`） |
| 複数の機能を組み合わせた完成例 | samples | [README](samples/README.md) |
| 導入・エミュレータ・配備・運用のコマンド | scripts | [README](scripts/README.md) |

## 他スキルとの使い分け

- 製品共通の Security Rules（言語・挙動・認証連携・テスト・デプロイ）は `rules/`、型と関数の一覧は `rules-reference/`（Firestore と Storage 用。RTDB は別の言語）、Firestore 固有の落とし穴とテストは `firestore/security-*`、RTDB 固有の構文・条件・索引は `database/security*`、Storage 固有のものは `storage/security*`。SQL Connect は Security Rules を使わず `@auth` で認可する。
- Firestore のサーバー側・運用（IAM、バックアップ、ロケーション、TTL、サーバー向けのインデックス管理）と、Firestore 用 Rules の詳細ガイド（構造・条件・フィールド単位の制御・クエリとの関係）は `gcp-databases-nosql`。
- バケットの IAM・署名付き URL・ストレージクラスなど Google Cloud Storage 側の機能は `gcp-storage`。Cloud SQL の運用は `gcp-databases-relational`。
- Cloud Run functions そのものは `gcp-run`。
- Gemini Developer API は `google-gemini-api`。

## 対象外

- Apple / Android / Flutter / Unity / C++ の専用ページと言語タブ、Node.js 以外のサーバー言語のコード例。
- GraphQL リファレンス（`docs/reference/sql-connect`）と各 SDK の API リファレンス。必要な点だけを各ページに取り込んだ。

## 鮮度・ライセンス

- 取得日: 2026-12-23。pin: `firebase` 13.5.1、`firebase-admin` 14.7.0、`firebase-functions` 7.4.1、`firebase-tools` 16.0.1、`@firebase/rules-unit-testing` 6.0.0、`geofire-common` 6.0.0、`@google-cloud/storage` 9.1.0。
- 出典: <https://firebase.google.com/docs/firestore>、<https://firebase.google.com/docs/database>、<https://firebase.google.com/docs/storage>、<https://firebase.google.com/docs/sql-connect>、<https://firebase.google.com/docs/rules>（各ページの `## Notes` に URL）。
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（<https://developers.google.com/terms/site-policies>）。
- 改変: 対象言語への絞り込み、本文の要約・再構成、公式コード例の一部修正（各ページの `Adapted` 行と `## Notes`）。
