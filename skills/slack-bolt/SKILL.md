---
name: slack-bolt
description: >
  Slack Bolt と Slack SDK・CLI の実装リファレンス。Bolt for JavaScript / Python / Java、@slack/bolt、slack_bolt、@slack/web-api、slack_sdk、WebClient、
  ack / say / respond、listener、middleware、Socket Mode、OAuth、Assistant、custom step、lazy listener、Deno Slack SDK、
  Slack CLI（slack run / slack deploy）、slack-github-action。
  メソッド・イベント仕様は slack-web-api、Block Kit・設計は slack-platform。
user-invocable: false
---

# slack-bolt

Slack アプリを実装するための SDK とツールのリファレンス。Bolt（JavaScript / Python / Java）、Node / Python / Java / Deno の SDK、Slack CLI、GitHub Action を扱う。

収録の基準: 2026-12-31 取得。事実（名前・型・値・コード）は公式の値、説明文は書き直し。
一次情報は各ページの `source`（frontmatter）が指す公式ページ。

## ディレクトリ構成

```text
skills/slack-bolt/
  SKILL.md
  references/
    bolt-js/                   # 40 ページ
      README.md
      getting-started.md
      listener-functions.md
      acknowledge.md
      middleware.md
      authenticating-oauth.md
      custom-steps.md
      using-the-assistant-class.md
      ...
    bolt-python/               # 16 ページ
      README.md
      getting-started.md
      app-class.md
      listener-arguments.md
      interactivity.md
      lazy-listeners.md
      oauth.md
      agents.md
      ...
    java/                      # 25 ページ（Bolt for Java と低レベル client）
      README.md
      sdk-modules-and-setup.md
      getting-started.md
      app-basics.md
      web-frameworks.md
      app-distribution.md
      web-api-basics.md
      client-configuration.md
      ...
    node-sdk/                  # 13 ページ
      README.md
      getting-started.md
      web-api.md
      web-api-transport.md
      webhook.md
      oauth.md
      socket-mode.md
      ...
    python-sdk/                # 17 ページ
      README.md
      installation.md
      web-client-messages.md
      web-client-async-and-rate-limits.md
      webhook-client.md
      oauth.md
      socket-mode.md
      ...
    deno-sdk/                  # 25 ページ
      README.md
      getting-started.md
      app-manifest.md
      functions.md
      workflows.md
      triggers.md
      datastores.md
      ...
    cli/                       # 24 ページ
      README.md
      overview.md
      project.md
      platform.md
      manifest.md
      errors-auth-and-access.md
      errors-apps-and-project.md
      errors-triggers-and-platform.md
      ...
    github-action/             # 5 ページ
      README.md
      configuration.md
      send-api-method.md
      send-incoming-webhook.md
      send-workflow-webhook.md
      cli-commands.md
  samples/
    README.md
    socket-mode-app-javascript.md
    socket-mode-app-python.md
    slash-command-java.md
    lazy-listeners-aws-lambda.md
    assistant-thread-reply.md
    custom-step-javascript.md
    deno-workflow.md
    incoming-webhook-notification.md
  scripts/
    README.md
    install.md
    cli-project.md
    cli-triggers-datastore.md
    cli-ci.md
```

## 探索手順

1. 先に言語・SDK でカテゴリを決める。JavaScript / TypeScript は `bolt-js` か `node-sdk`、Python は `bolt-python` か `python-sdk`、JVM（Java / Kotlin など）は `java`、Slack-hosted の workflow app（TypeScript）は `deno-sdk`。CLI は `cli`、GitHub Actions は `github-action`
2. Bolt と低レベル SDK は用途で選ぶ
   - イベント・slash command・interactivity を listener で受けるアプリは Bolt（`bolt-js` / `bolt-python` / `java` の Bolt 系ページ）
   - Web API の呼び出し、webhook 投稿、OAuth や Socket Mode の client 単体利用は `node-sdk` / `python-sdk` / `java` の client 系ページ。SCIM と Audit Logs の client は `python-sdk` か `java`
   - `java` は Bolt と低レベル client の両方を 1 カテゴリに収録する
   - `node-sdk` の `@slack/events-api` と `@slack/interactive-messages` は EOL。Node での HTTP 受信は `bolt-js` を確認する
3. 下記マッピング表で目的の行を探し、`references/<category>/README.md` の索引でページを特定して Read する
4. CLI のエラーコードは `references/cli/` の `errors-*.md` を見る。ログイン・承認・team・sandbox 系は `errors-auth-and-access.md`、app・manifest・project・hook・server 系は `errors-apps-and-project.md`、trigger・datastore・channel・upload 系は `errors-triggers-and-platform.md`
5. `slack run` / `slack deploy` のコマンド仕様は `references/cli/platform.md`、Deno アプリでの開発とデプロイの流れは `references/deno-sdk/` の `local-development.md` / `deployment.md`
6. 実装の形を知りたいときは `samples/README.md`、コマンドは `scripts/README.md` を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Bolt for JavaScript の listener・`ack` / `say` / `respond`・モーダル・App Home | bolt-js | [references/bolt-js/README.md](references/bolt-js/README.md) |
| Bolt JS の middleware・OAuth・receiver・Socket Mode・エラー処理 | bolt-js | [references/bolt-js/README.md](references/bolt-js/README.md) |
| Bolt JS の Assistant class・custom step・AWS Lambda / Heroku / Vercel へのデプロイ | bolt-js | [references/bolt-js/README.md](references/bolt-js/README.md) |
| Bolt JS のバージョン移行（v2 から v5） | bolt-js | [references/bolt-js/README.md](references/bolt-js/README.md) |
| Bolt for Python の listener 引数・interactivity・モーダル | bolt-python | [references/bolt-python/README.md](references/bolt-python/README.md) |
| Bolt for Python の OAuth・Socket Mode・HTTP adapter・async | bolt-python | [references/bolt-python/README.md](references/bolt-python/README.md) |
| FaaS 向けの lazy listener・custom step・agent 機能（Python） | bolt-python | [references/bolt-python/README.md](references/bolt-python/README.md) |
| Bolt for Java の listener・middleware・Web フレームワーク統合 | java | [references/java/README.md](references/java/README.md) |
| Bolt for Java のアプリ配布（OAuth）・custom step・AI apps | java | [references/java/README.md](references/java/README.md) |
| Java の API client（MethodsClient・rate limit・webhook・SCIM・Audit Logs） | java | [references/java/README.md](references/java/README.md) |
| `@slack/web-api` の `WebClient`・retry・ファイルアップロード | node-sdk | [references/node-sdk/README.md](references/node-sdk/README.md) |
| `@slack/webhook`・`@slack/oauth`・`@slack/socket-mode` の単体利用 | node-sdk | [references/node-sdk/README.md](references/node-sdk/README.md) |
| `slack_sdk` の `WebClient` / `AsyncWebClient`・ストリーミング・ファイル | python-sdk | [references/python-sdk/README.md](references/python-sdk/README.md) |
| Python の webhook・OAuth・Socket Mode・SCIM・Audit Logs client | python-sdk | [references/python-sdk/README.md](references/python-sdk/README.md) |
| `slackclient` からの移行 | python-sdk | [references/python-sdk/README.md](references/python-sdk/README.md) |
| Deno Slack SDK の function・workflow・form・interactivity | deno-sdk | [references/deno-sdk/README.md](references/deno-sdk/README.md) |
| trigger（link / scheduled / event / webhook）・datastore・外部認証 | deno-sdk | [references/deno-sdk/README.md](references/deno-sdk/README.md) |
| Slack functions・connector functions・データ型・manifest | deno-sdk | [references/deno-sdk/README.md](references/deno-sdk/README.md) |
| CLI のインストール・認証・project 作成・`slack run` / `slack deploy` | cli | [references/cli/README.md](references/cli/README.md) |
| manifest・trigger・datastore・環境変数などの CLI コマンド | cli | [references/cli/README.md](references/cli/README.md) |
| CLI のエラーコード・CI/CD・Enterprise Grid・hooks | cli | [references/cli/README.md](references/cli/README.md) |
| GitHub Actions から Web API や webhook で通知する（slack-github-action） | github-action | [references/github-action/README.md](references/github-action/README.md) |
| GitHub Actions で Slack CLI を実行する・エラー処理や retry を設定する | github-action | [references/github-action/README.md](references/github-action/README.md) |
| Socket Mode・slash command・lazy listener の実例を見たい | samples | [samples/README.md](samples/README.md) |
| Assistant・custom step・Deno workflow・incoming webhook の実例を見たい | samples | [samples/README.md](samples/README.md) |
| SDK のインストールと環境変数の設定コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
| CLI の作成・実行・デプロイ・trigger / datastore・CI のコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |

## 他スキルとの使い分け

| スキル | 担当 |
| --- | --- |
| `slack-web-api` | メソッド・イベント・scope・エラーの仕様と HTTP の基礎 |
| `slack-platform` | 認可・メッセージ設計・Block Kit・UI・AI agent・アプリ管理・Enterprise |
| `slack-bolt`（本スキル） | SDK（Bolt JS / Python / Java、Node / Python / Deno SDK）と Slack CLI・GitHub Action |
