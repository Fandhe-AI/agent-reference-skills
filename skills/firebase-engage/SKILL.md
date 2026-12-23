---
name: firebase-engage
description: >
  Firebase Cloud Messaging（FCM）の Web JS SDK / Admin Node.js SDK / HTTP v1 API リファレンス。プッシュ通知。getMessaging、register、onMessage、onBackgroundMessage、send、sendEachForMulticast、messages:send、topic 配信、FID / 登録トークン管理、TTL・優先度、クォータ、BigQuery エクスポート。
user-invocable: false
---

# firebase-engage

Firebase の配信・分析・品質系のリファレンス。分割して追加中で、現時点の収録は Cloud Messaging（FCM）のみ。対象言語は Web（JavaScript / TypeScript）と Node.js、および言語に依存しない内容（REST・コンソール・運用）。参照本文は英語。

## 対象バージョンと取得日

| パッケージ | 版 |
| --- | --- |
| `firebase` | 13.5.1 |
| `firebase-admin` | 14.7.0 |
| `firebase-functions` | 7.4.1 |
| `firebase-tools` | 16.0.1 |

公式ページの取得日は 2026-12-23。公式の誤りを直した箇所は各ページの `## Notes` に英語で記載。`AndroidConfigV2` は preview。

## 出典とライセンス

- 出典: [Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging)（各ページの frontmatter と `## Notes` に URL）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（[Google Developers Site Policies](https://developers.google.com/terms/site-policies)）
- 改変あり: 抜粋・再構成・訂正を加えている。公式と異なるコードは `Adapted (not in the official docs):` 行、別ページから借りたコードは `Snippet taken from` 行を直前に置く

## 収録範囲外

- iOS・Android・Flutter・Unity・C++ の専用ページと言語タブ、Java・Python・Go・C# の例、SDK API リファレンス（サーバーから指定する Android・iOS 向けの配信オプションは収録）
- 登録トークンから FID への移行ガイド（[tokens-to-fids](https://firebase.google.com/docs/cloud-messaging/migrate/tokens-to-fids)）

## 他スキルとの使い分け

- `firebase-hosting-functions` — 送信元となる Cloud Functions for Firebase の実装
- `firebase-auth-ai` — Firebase Authentication
- `firebase-data` — Cloud Firestore などへの登録情報の保存
- `gcp-security` — IAM の本体

## ディレクトリ構成

```text
skills/firebase-engage/
  SKILL.md
  references/
    cloud-messaging/   # README.md（索引）+ 33 ページ
```

## 探索手順

1. 下の表でページを選ぶ。迷う場合は [references/cloud-messaging/README.md](references/cloud-messaging/README.md) を読む
2. 該当ページの `## Signature / Usage` のコードを確認し、`## Notes` の訂正と注意を読む

## タスク → カテゴリ マッピング

| タスク | カテゴリ（索引） | ページ（`references/cloud-messaging/`） |
| --- | --- | --- |
| 概要・構成・サーバー準備 | [cloud-messaging](references/cloud-messaging/README.md) | `overview`、`fcm-architecture`、`server-environment` |
| Web の導入と受信 | [cloud-messaging](references/cloud-messaging/README.md) | `web-get-started`、`web-receive-messages` |
| FID・登録トークンの管理 | [cloud-messaging](references/cloud-messaging/README.md) | `manage-tokens` |
| サーバー・コンソールからの送信 | [cloud-messaging](references/cloud-messaging/README.md) | `send-admin-sdk`、`send-v1-api`、`send-v2-api`、`send-firebase-console` |
| 送信エラー | [cloud-messaging](references/cloud-messaging/README.md) | `error-codes`、`troubleshooting` |
| topic 配信 | [cloud-messaging](references/cloud-messaging/README.md) | `topic-messaging`、`manage-topic-subscriptions`、`send-topic-messages` |
| デバイスグループ（廃止予定）と移行 | [cloud-messaging](references/cloud-messaging/README.md) | `device-group`、`migrate-off-device-groups` |
| メッセージ種別・優先度・TTL・折りたたみ | [cloud-messaging](references/cloud-messaging/README.md) | `customize-messages-set-message-type`、`customize-messages-setting-message-priority`、`customize-messages-setting-message-lifespan`、`customize-messages-collapsible-message-types`、`android-message-priority` |
| プラットフォーム別指定・多言語化・Live Activity・暗号化 | [cloud-messaging](references/cloud-messaging/README.md) | `customize-messages-cross-platform`、`customize-messages-localize-messages`、`customize-messages-live-activity`、`encryption` |
| クォータ・大量送信 | [cloud-messaging](references/cloud-messaging/README.md) | `throttling-and-quotas`、`scale-fcm` |
| 到達状況の分析 | [cloud-messaging](references/cloud-messaging/README.md) | `understand-delivery`、`fcm-bigquery-ai` |
| ネットワーク・権限・監査 | [cloud-messaging](references/cloud-messaging/README.md) | `network-configuration`、`control-access`、`cloud-audit-logs` |
