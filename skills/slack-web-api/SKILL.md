---
name: slack-web-api
description: >
  Slack Web API のメソッド・イベント・OAuth scope 仕様リファレンス。chat.postMessage、conversations.*、users.*、
  files.*、views.*、admin.*、Events API、Socket Mode、rate limit（Tier / Retry-After）、cursor pagination、エラーコード。
  HTTP 署名検証、url_verification、chat.startStream、オブジェクト型、block_actions / view_submission payload。
  認可・Block Kit は slack-platform、SDK・CLI は slack-bolt。
user-invocable: false
---

# slack-web-api

Slack Web API — メソッド・イベント・OAuth scope・エラーコードの仕様と、HTTP で呼び出す・受け取るための基礎をまとめたリファレンス。
ページネーション、レート制限、Events API、Socket Mode、オブジェクト型、interaction payload を含む。

収録の基準: 2026-12-31 取得。事実（名前・型・値・コード）は公式の値、説明文は書き直し。
一次情報は各ページの `source`（frontmatter）が指す公式ページ。

## ディレクトリ構成

```text
skills/slack-web-api/
  SKILL.md
  references/
    basics/            # 13 ページ
      README.md
      web-api.md
      pagination.md
      rate-limits.md
      common-errors.md
      events-api.md
      http-request-urls.md
      socket-mode.md
      conversations-and-slack-connect.md
      real-time-search-api.md
      user-presence-and-status.md
      calls-api.md
      postman.md
      slack-status-api.md
    methods/           # 384 メソッド / 51 family
      README.md
      <family>/
        README.md
        <method>.md
    events/            # 124 ページ
      README.md
      <event>.md
      message-subtypes-channel.md
      message-subtypes-content.md
    scopes/            # 133 scope を 4 ページに分類
      README.md
      admin.md
      conversations-messaging.md
      users-team.md
      other.md
    objects-types/     # 19 ページ
      README.md
      conversation-object.md
      user-object.md
      file-object.md
      block_actions-payload.md
      view-interactions-payload.md
      ...
  samples/
    README.md
    web-api-call-and-errors.md
    cursor-pagination.md
    rate-limit-retry.md
    file-upload.md
    events-url-verification.md
    socket-mode-connection.md
    chat-streaming.md
  scripts/
    README.md
    curl.md
    slack-api-cli.md
```

method の family 一覧:

- `admin.*`: `admin.analytics` `admin.apps` `admin.audit` `admin.auth` `admin.barriers` `admin.conversations` `admin.emoji` `admin.functions` `admin.inviteRequests` `admin.roles` `admin.slackbot` `admin.teams` `admin.usergroups` `admin.users` `admin.workflows`
- その他: `agents` `api` `apps` `assistant` `auth` `blocks` `bookmarks` `bots` `calls` `canvases` `chat` `conversations` `dialog` `dnd` `emoji` `entity` `files` `functions` `migration` `oauth` `openid` `pins` `reactions` `reminders` `rtm` `search` `slackLists` `slackbot` `stars` `team` `todos` `tooling` `usergroups` `users` `views` `workflows`

## 探索手順

1. メソッド名が分かっているときは `references/methods/<family>/<method>.md` を直接開く
   - `<method>` はメソッド名の全体（`chat/chat.postMessage.md`）
   - `<family>` は名前の最初の `.` より前（`chat.postMessage` → `chat/`）。`admin.*` だけは 2 番目の `.` より前（`admin.conversations.archive` → `admin.conversations/`）
   - 大文字小文字は公式名のまま（`slackLists`、`admin.inviteRequests`）
   - 取り違えやすい例: `users.conversations` は `users/`、`agents.conversations.*` は `agents/`、`slackbot/` と `admin.slackbot/` は別
2. メソッド名が分からないときは [references/methods/README.md](references/methods/README.md) で family を選び、その `README.md` で目的のメソッドを特定する
3. イベントは `references/events/`。ファイル名はイベント名（`message.channels.md` のようにドットもそのまま）。message の subtype は `message-subtypes-*.md`
4. scope は `references/scopes/`。1 scope 1 ファイルではないため、[references/scopes/README.md](references/scopes/README.md) で scope 名を探してから該当ページを読む
5. エラーはメソッドページの「Method-specific errors」（節が無いページもある）を読み、全メソッド共通のエラーは `references/basics/common-errors.md` を読む
6. それ以外は下記マッピング表でカテゴリを選び、`README.md` で目的のページを特定して Read する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| リクエスト形式・認証ヘッダー・レスポンス形式を知りたい | basics | [references/basics/README.md](references/basics/README.md) |
| cursor pagination・rate limit（HTTP 429 / `Retry-After`）を扱いたい | basics | [references/basics/README.md](references/basics/README.md) |
| Events API・HTTP request URL・Socket Mode の受信方式を知りたい | basics | [references/basics/README.md](references/basics/README.md) |
| Slack Connect・Real-time Search API・Calls API・Status API を使いたい | basics | [references/basics/README.md](references/basics/README.md) |
| `chat.postMessage` などでメッセージを送信・更新・削除したい | methods | [references/methods/README.md](references/methods/README.md) |
| `conversations.*` / `users.*` / `files.*` の引数・scope・エラーを知りたい | methods | [references/methods/README.md](references/methods/README.md) |
| `views.*` でモーダル・App Home を開く・公開するメソッド仕様を知りたい | methods | [references/methods/README.md](references/methods/README.md) |
| `admin.*` で組織・workspace を管理したい | methods | [references/methods/README.md](references/methods/README.md) |
| `app_mention` / `message.*` などのイベントの payload と必要 scope を知りたい | events | [references/events/README.md](references/events/README.md) |
| チャンネル・ファイル・ユーザー・アプリ関連のイベントを探したい | events | [references/events/README.md](references/events/README.md) |
| scope の説明と、その scope で使えるメソッド・イベントを調べたい | scopes | [references/scopes/README.md](references/scopes/README.md) |
| `chat:write` や `users:read.email` が Bot / User のどちらのトークンで使えるか知りたい | scopes | [references/scopes/README.md](references/scopes/README.md) |
| conversation / user / file オブジェクトのフィールドを知りたい | objects-types | [references/objects-types/README.md](references/objects-types/README.md) |
| `block_actions` / `view_submission` / shortcut の interaction payload を解析したい | objects-types | [references/objects-types/README.md](references/objects-types/README.md) |
| 呼び出しとエラー処理・ページング・429 再試行・ファイルアップロードの実例を見たい | samples | [samples/README.md](samples/README.md) |
| 署名検証と `url_verification`・Socket Mode 接続・ストリーミング返信の実例を見たい | samples | [samples/README.md](samples/README.md) |
| curl や `slack api` コマンドで呼び出したい | scripts | [scripts/README.md](scripts/README.md) |

## 他スキルとの使い分け

| スキル | 担当 |
| --- | --- |
| `slack-web-api`（本スキル） | メソッド・イベント・scope・エラーの仕様と HTTP の基礎 |
| `slack-platform` | 認可・メッセージ設計・Block Kit・UI・AI agent・アプリ管理・Enterprise |
| `slack-bolt` | SDK（Bolt JS / Python / Java、Node / Python / Deno SDK）と Slack CLI・GitHub Action |
