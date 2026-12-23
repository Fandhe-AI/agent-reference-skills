---
name: firebase-engage
description: >
  Firebase Cloud Messaging（FCM）の Web JS SDK / Admin Node.js SDK / HTTP v1 API リファレンス。プッシュ通知。getMessaging、register、onMessage、onBackgroundMessage、send、sendEachForMulticast、messages:send、topic 配信、FID / 登録トークン管理、TTL・優先度、クォータ、BigQuery エクスポート。Remote Config の Web SDK（fetchAndActivate、onConfigUpdate）、サーバーテンプレート（getServerTemplate）、条件式、テンプレート管理、ロールアウト、パーソナライズ。
user-invocable: false
---

# firebase-engage

Firebase の配信・分析・品質系のリファレンス。分割して追加中で、現時点の収録は Cloud Messaging（FCM）と Remote Config。対象言語は Web（JavaScript / TypeScript）と Node.js、および言語に依存しない内容（REST・コンソール・運用）。参照本文は英語。

## 対象バージョンと取得日

| パッケージ | 版 |
| --- | --- |
| `firebase` | 13.5.1 |
| `firebase-admin` | 14.7.0 |
| `firebase-functions` | 7.4.1 |
| `firebase-tools` | 16.0.1 |

公式ページの取得日は 2026-12-23。公式の誤りを直した箇所は各ページの `## Notes` に英語で記載。`AndroidConfigV2` と Remote Config のサーバーテンプレートは preview。

## 出典とライセンス

- 出典: [Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging)、[Firebase Remote Config](https://firebase.google.com/docs/remote-config)（各ページの frontmatter と `## Notes` に URL）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（[Google Developers Site Policies](https://developers.google.com/terms/site-policies)）
- 改変あり: 抜粋・再構成・訂正を加えている。公式と異なるコードは `Adapted (not in the official docs):` 行、別ページから借りたコードは `Snippet taken from` 行を直前に置く

## 収録範囲外

- iOS・Android・Flutter・Unity・C++ の専用ページと言語タブ、Java・Python・Go・C# の例、SDK API リファレンス（サーバーから指定する Android・iOS 向けの配信オプションは収録）
- Remote Config のクライアント／サーバーテンプレート管理の個別ガイド（[templates/client](https://firebase.google.com/docs/remote-config/templates/client)、[templates/server](https://firebase.google.com/docs/remote-config/templates/server)、[parameters/server](https://firebase.google.com/docs/remote-config/parameters/server)）

## 他スキルとの使い分け

- `firebase-hosting-functions` — Cloud Functions for Firebase の実装（送信元、Remote Config のトリガー）
- `firebase-auth-ai` — Firebase Authentication、Firebase AI Logic
- `firebase-data` — Cloud Firestore などへの登録情報の保存
- `gcp-security` — IAM の本体

## ディレクトリ構成

```text
skills/firebase-engage/
  SKILL.md
  references/
    cloud-messaging/   # README.md（索引）+ 34 ページ
    remote-config/     # README.md（索引）+ 36 ページ
```

## 探索手順

1. 下の表でページを選ぶ。迷う場合はカテゴリの README.md（索引）を読む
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
| パラメータ・条件式・Analytics によるターゲティング | [remote-config](references/remote-config/README.md) | `parameters`、`parameters-client`、`condition-reference`、`config-analytics` |
| テンプレートの取得・公開・ロールバック（Admin SDK・REST・CLI） | [remote-config](references/remote-config/README.md) | `templates`、`automate-rc`、`extend-with-functions` |
| サーバー（Node.js）での評価、Gemini の設定 | [remote-config](references/remote-config/README.md) | `server`、`solution-server`、`solutions-rc-for-ai-logic` |
| 段階的リリース | [remote-config](references/remote-config/README.md) | `rollouts`、`rollouts-about`、`rollouts-get-started`、`use-cases-percentage-rollouts` |
| パーソナライズ（iOS・Android など。Web は対象外） | [remote-config](references/remote-config/README.md) | `personalization`、`personalization-about`、`personalization-get-started`、`personalization-use-cases`、`personalization-bigquery` |
| 用途別の設定例 | [remote-config](references/remote-config/README.md) | `use-cases`、`use-cases-promo-banners`、`use-cases-first-time-app-use`、`use-cases-limited-testing-group`、`use-cases-json-configurations`、`use-cases-slack-email-updates`、`use-cases-minimum-version` |
| 上限・料金・FAQ | [remote-config](references/remote-config/README.md) | `quotas-limits`、`pricing`、`faq-and-troubleshooting` |
