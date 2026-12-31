---
name: slack-platform
description: >
  Slack アプリ開発の設計リファレンス。Block Kit、modal、App Home（ホームタブ）、slash command（スラッシュコマンド）、shortcut、
  interactivity、OAuth v2 インストール、request signing（署名検証）、incoming webhook、AI agent、Slack MCP server、app manifest。
  Work Objects、unfurl、Sign in with Slack、token rotation、PKCE、Marketplace、GovSlack、Enterprise org、SCIM、Audit Logs（監査ログ）。
  メソッド・イベント仕様は slack-web-api、SDK・CLI は slack-bolt。
user-invocable: false
---

# slack-platform

Slack アプリの設計と構築のリファレンス。認可、メッセージ設計、Block Kit、UI と interactivity、AI agent、アプリ管理、Enterprise 向け機能を扱う。

収録の基準: 2026-12-31 取得。事実（名前・型・値・コード）は公式の値、説明文は書き直し。
一次情報は各ページの `source`（frontmatter）が指す公式ページ。

## ディレクトリ構成

```text
skills/slack-platform/
  SKILL.md
  references/
    auth/                      # 11 ページ
      README.md
      oauth-installation.md
      verifying-requests.md
      tokens.md
      token-rotation.md
      pkce.md
      sign-in-with-slack.md
      security-best-practices.md
      ...
    messaging/                 # 19 ページ
      README.md
      sending-messages.md
      formatting-message-text.md
      interactive-messages.md
      incoming-webhooks.md
      unfurling-links.md
      files.md
      work-objects-overview.md
      ...
    block-kit/                 # 63 ページ
      README.md
      blocks.md
      <name>-block.md
      <name>-element.md
      <name>-object.md
      ...
    surfaces-interactivity/    # 14 ページ
      README.md
      surfaces.md
      app-home.md
      modals.md
      modal-updates.md
      user-interaction.md
      shortcuts.md
      slash-commands.md
      workflows.md
      ...
    ai-agents/                 # 27 ページ
      README.md
      agent-overview.md
      developing-agents.md
      agent-responses.md
      agent-sessions.md
      mcp-server.md
      mcp-client.md
      slack-code-overview.md
      ...
    app-management/            # 12 ページ
      README.md
      quickstart.md
      app-manifests.md
      distribution.md
      marketplace-guidelines.md
      govslack.md
      ...
    admin-enterprise/          # 20 ページ
      README.md
      organization-ready-apps.md
      audit-logs-api.md
      scim-api.md
      legal-holds-api.md
      enterprise-search.md
      ...
    legacy-changelog/          # 4 ページ
      README.md
      legacy-features.md
      changelog-2026.md
      changelog-2026-tools.md
      changelog-2025.md
  samples/
    README.md
    app-manifest.md
    oauth-installation.md
    request-signature-verification.md
    modal-input-validation.md
    approval-message.md
    app-home-publish.md
    agent-response-streaming.md
  scripts/
    README.md
    app-setup.md
    oauth.md
    messages.md
```

## 探索手順

1. 下記マッピング表で、依頼の内容に合うカテゴリを探す
2. `references/<category>/README.md` の索引で目的のページを特定する
3. 該当ページを Read する
4. Block Kit の部品は `references/block-kit/` の `<name>-block.md` / `<name>-element.md` / `<name>-object.md` を開く（`rich-text-*-elements.md` のように複数形のページもある。名前が分からないときは `README.md`）
5. 実装の形を知りたいときは `samples/README.md`、コマンドは `scripts/README.md` を確認する
6. 廃止予定・移行期限・最近の変更が関係するときは `references/legacy-changelog/README.md` も確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Slack アプリを作る・Slack CLI で始める・sandbox やホスティングを選ぶ | app-management | [references/app-management/README.md](references/app-management/README.md) |
| app manifest を書く・更新する・export する | app-management | [references/app-management/README.md](references/app-management/README.md) |
| 配布・Marketplace 申請・再インストール条件・Add to Slack・GovSlack | app-management | [references/app-management/README.md](references/app-management/README.md) |
| OAuth インストール（OAuth v2）・PKCE・token の種類とローテーション | auth | [references/auth/README.md](references/auth/README.md) |
| 署名検証（request signing）・mutual TLS・セキュリティ対策 | auth | [references/auth/README.md](references/auth/README.md) |
| Sign in with Slack・外部サービスとのアカウント連携・Connect ボタン | auth | [references/auth/README.md](references/auth/README.md) |
| メッセージの送信・予約・更新・削除・取得の設計、mrkdwn 書式 | messaging | [references/messaging/README.md](references/messaging/README.md) |
| ボタン付きメッセージ・incoming webhook・message metadata | messaging | [references/messaging/README.md](references/messaging/README.md) |
| リンク展開（unfurl）・Work Objects・ファイル・remote files | messaging | [references/messaging/README.md](references/messaging/README.md) |
| ブロック・要素の JSON フィールドと上限を知りたい | block-kit | [references/block-kit/README.md](references/block-kit/README.md) |
| 入力フォーム・セレクトメニュー・日付ピッカーなどを組む | block-kit | [references/block-kit/README.md](references/block-kit/README.md) |
| rich text・Markdown ブロック・表・グラフ・カード表示 | block-kit | [references/block-kit/README.md](references/block-kit/README.md) |
| モーダルを開く・更新する・送信を検証する | surfaces-interactivity | [references/surfaces-interactivity/README.md](references/surfaces-interactivity/README.md) |
| ホームタブ（App Home）を公開する | surfaces-interactivity | [references/surfaces-interactivity/README.md](references/surfaces-interactivity/README.md) |
| スラッシュコマンド・shortcut・ack と `response_url` / `trigger_id` の扱い | surfaces-interactivity | [references/surfaces-interactivity/README.md](references/surfaces-interactivity/README.md) |
| Canvas・List・deep link・Workflow Builder の custom step・UI 設計指針 | surfaces-interactivity | [references/surfaces-interactivity/README.md](references/surfaces-interactivity/README.md) |
| AI エージェントを作る・応答のストリーミング・session とステータス | ai-agents | [references/ai-agents/README.md](references/ai-agents/README.md) |
| MCP（Slack MCP server への接続・Slackbot の MCP client・MCP Apps） | ai-agents | [references/ai-agents/README.md](references/ai-agents/README.md) |
| Slack Code（code channel）・Agentforce や外部 agent 連携・agent の governance | ai-agents | [references/ai-agents/README.md](references/ai-agents/README.md) |
| Enterprise org 対応アプリ・org 全体インストール・管理者向け API | admin-enterprise | [references/admin-enterprise/README.md](references/admin-enterprise/README.md) |
| 監査ログ（Audit Logs API）・anomalous event・Legal Holds | admin-enterprise | [references/admin-enterprise/README.md](references/admin-enterprise/README.md) |
| SCIM でのユーザー・グループのプロビジョニング | admin-enterprise | [references/admin-enterprise/README.md](references/admin-enterprise/README.md) |
| Enterprise Search アプリを作る | admin-enterprise | [references/admin-enterprise/README.md](references/admin-enterprise/README.md) |
| legacy 機能の期限と代替・2025 年と 2026 年の変更 | legacy-changelog | [references/legacy-changelog/README.md](references/legacy-changelog/README.md) |
| manifest・OAuth インストール・署名検証の実例を見たい | samples | [samples/README.md](samples/README.md) |
| モーダル・承認ボタン・ホームタブ・agent ストリーミングの実例を見たい | samples | [samples/README.md](samples/README.md) |
| manifest の検証と作成・token 操作・webhook 投稿のコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |

## 他スキルとの使い分け

| スキル | 担当 |
| --- | --- |
| `slack-web-api` | メソッド・イベント・scope・エラーの仕様と HTTP の基礎 |
| `slack-platform`（本スキル） | 認可・メッセージ設計・Block Kit・UI・AI agent・アプリ管理・Enterprise |
| `slack-bolt` | SDK（Bolt JS / Python / Java、Node / Python / Deno SDK）と Slack CLI・GitHub Action |
