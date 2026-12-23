---
name: firebase-data
description: >
  Firebase データ系リファレンス。Cloud Firestore を Web SDK(modular)・Admin SDK(Node.js)・Firebase CLI から使う。
  setDoc / getDocs / onSnapshot / query / where / runTransaction / writeBatch、オフラインキャッシュ、インデックス、料金、
  Security Rules の落とし穴とエミュレータテスト(rules-unit-testing)、Cloud Functions の Firestore トリガー
  (onDocumentWritten)、集計・分散カウンター・プレゼンス・ベクトル検索。
user-invocable: false
---

# firebase-data

Firebase のデータ系を Firebase SDK / CLI から使うためのリファレンス。現時点の収録は Cloud Firestore のみ。対象は Web(JS/TS)・Node.js と言語に依存しない内容。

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
```

## 探索手順

1. 下のマッピング表でタスクに合うページを選ぶ。
2. 迷うときは `references/firestore/README.md` の索引表を読む。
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
| 集計・カウンター・プレゼンス・生成 AI | firestore | [README](references/firestore/README.md)（solutions-*） |

## 他スキルとの使い分け

- Firestore のサーバー側・運用（IAM、バックアップ、ロケーション、TTL、サーバー向けのインデックス管理、Rules の条件の詳細）は `gcp-databases-nosql`。
- Cloud Run functions そのものは `gcp-run`。
- Gemini Developer API は `google-gemini-api`。

## 対象外

- Apple / Android / Flutter / Unity / C++ の専用ページと言語タブ、Node.js 以外のサーバー言語のコード例。
- Realtime Database、Cloud Storage、SQL Connect、Security Rules 言語リファレンスはこのスキルに未収録。

## 鮮度・ライセンス

- 取得日: 2026-12-23。pin: `firebase` 13.5.1、`firebase-admin` 14.7.0、`firebase-functions` 7.4.1、`firebase-tools` 16.0.1、`@firebase/rules-unit-testing` 6.0.0。
- 出典: <https://firebase.google.com/docs/firestore>（各ページの `## Notes` に URL）。
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（<https://developers.google.com/terms/site-policies>）。
- 改変: 対象言語への絞り込み、本文の要約・再構成、公式コード例の一部修正（各ページの `Adapted` 行と `## Notes`）。
