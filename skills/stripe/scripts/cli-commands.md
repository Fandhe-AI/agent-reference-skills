# CLI Commands

Stripe CLI のよく使うコマンド集。

## 認証

```sh
stripe login
```

ブラウザ経由でアカウントと接続する。認証情報は OS の資格情報ストア（利用できる場合）に保存され、セッションは自動更新される。v1.50.0 より新しい CLI は、事前に Administrator または IAM Admin が Dashboard で CLI アクセスを有効化する必要がある。認証済みの場合は現在のセッションを維持する。(Source: https://docs.stripe.com/cli/login, retrieved 2026-12-24)

## 非対話環境でのログイン

```sh
stripe login --non-interactive
```

ブラウザ URL・確認コード・次に実行するコマンドを JSON で出力して終了する（標準入力が端末でない場合は自動でこの動作）。承認後に出力の `next_step`（`stripe login --complete <poll-url>`）を実行する。

## 別のセッションでログインし直す

```sh
stripe login --new-session
```

現在の認証を失効させて新しいセッションでログインする。

## API キーでログイン

```sh
stripe login --interactive
```

API キーを手入力する。単発の実行で別のキーを使う場合はグローバルフラグ `--api-key <key>` を使う。(Source: https://docs.stripe.com/cli/api_keys, retrieved 2026-12-24)

## プロジェクト別ログイン

```sh
stripe login --project-name="<project>"
```

## ログアウト

```sh
stripe logout
```

## 全プロジェクトからログアウト

```sh
stripe logout --all
```

## サンドボックスの作成（メールアドレス指定）

```sh
stripe sandbox create --email you@example.com
```

CLI が未ログインの場合、アカウント登録なしでテスト API キー付きの新しいサンドボックスを発行し、キーを現在の CLI プロファイルに保存する。本番アカウントを選択してログイン中の場合、`stripe sandbox create <name>` はそのアカウント配下にサンドボックスを作成し、既定で本番の設定とデータをコピーする（空で作るには `--create-blank` と `--country`）。API キーで利用中の場合は Dashboard のサンドボックス管理ページを開く。サンドボックスは 7 日で失効する。(Source: https://docs.stripe.com/cli/sandbox, retrieved 2026-12-24)

## サンドボックスの作成（git config から推定）

```sh
stripe sandbox create --from-git
```

`git config user.email` と `git config user.name` からメールアドレスと氏名を推定する。`--email` とは同時に指定できない。`--full-name <name>` で氏名を指定、`--non-interactive` で入力待ちなしに出力できる。

## サンドボックスの引き継ぎ（claim）

```sh
stripe sandbox claim
```

有効なサンドボックスの claim URL をブラウザで開く。claim 後は `stripe login` で永続キーを取得する。`--non-interactive` で URL を直接出力する。

## AI コーディングエージェント向けツールのセットアップ

```sh
stripe agent setup
```

Claude Code・Codex・Cursor・Grok・Kiro・OpenClaw を検出し、Stripe のプラグイン・スキル・MCP サーバーをインストールする。主なフラグ: `--client <client>`（`claude-code` / `codex` / `cursor` / `grok` / `kiro` / `openclaw`）、`--force`、`--json`、`--status`、`-y, --yes`。(Source: https://docs.stripe.com/cli/agent/setup, retrieved 2026-12-24)

## エージェントツールの導入状況の確認

```sh
stripe agent setup --status
```

## ドキュメントページの閲覧

```sh
stripe docs /payments
```

docs.stripe.com のページをターミナルで読む。`--no-pager` でページャーを使わず標準出力へ、`--non-interactive` で対話ブラウザなしに出力する。

## API リファレンスの閲覧（パス指定）

```sh
stripe docs /api/customers
```

## API リファレンスの検索（リソース名）

```sh
stripe docs api product
```

## API リファレンスの検索（HTTP メソッドとパス）

```sh
stripe docs api GET /v1/products
```

## API リファレンスの検索（イベントタイプ）

```sh
stripe docs api charge.succeeded
```

## ドキュメントのキーワード検索

```sh
stripe docs search refund
```

フレーズ検索はクォートで囲む。

```sh
stripe docs search "dispute evidence"
```

## Webhook イベントのローカル転送

```sh
stripe listen --all-snapshot --forward-to localhost:4242/webhooks
```

転送には `--events`・`--all-snapshot`・`--all-thin` のいずれかが必要（`--events '*'` は不可）。公式ガイドは `--all-snapshot` に Stripe CLI v1.51.0 以降を要求する。(Source: https://docs.stripe.com/cli/listen, https://docs.stripe.com/webhooks, retrieved 2026-12-24)

## 特定イベントのみ転送

```sh
stripe listen --events payment_intent.created,customer.created,charge.succeeded --forward-to localhost:4242/webhooks
```

## 登録済みエンドポイントの設定をロードして転送

Adapted (not in the official docs): added `--all-snapshot`, because `--forward-to` without an event selection exits with an error.

```sh
stripe listen --load-from-webhooks-api --all-snapshot --forward-to localhost:4242
```

## テストイベントのトリガー

```sh
stripe trigger checkout.session.completed
```

## テストイベントのトリガー（パラメーターのオーバーライド）

```sh
stripe trigger payment_intent.succeeded --override payment_intent:amount=9999
```

## API リクエストログのリアルタイム表示

```sh
stripe logs tail
```

## ログフィルタリング（HTTP メソッド）

```sh
stripe logs tail --filter-http-method POST
```

## ログフィルタリング（ステータスコード種別）

```sh
stripe logs tail --filter-status-code-type 4XX
```

## Fixtures ファイルによる一括 API リクエスト

```sh
stripe fixtures ./fixtures.json
```

fixtures.json は複数の API リクエストをまとめて実行できる。レスポンス変数を `${name:id}` で参照可能。

## Fixtures のパラメーターオーバーライド

```sh
stripe fixtures ./fixtures.json --override plan:product.name=NewName
```

## GET リクエスト

```sh
stripe get /v1/charges --limit 50
```

## POST リクエスト

```sh
stripe post /v1/payment_intents -d amount=2000 -d currency=usd
```

## DELETE リクエスト

> **警告**: DELETE リクエストはリソースを削除する。本番環境では `--live` フラグ使用時に注意すること。

```sh
stripe delete /v1/customers/cus_9s6XKzkNRiz8i3
```

## カスタマーの作成

```sh
stripe customers create --email=billing@example.com --name="Jenny Rosen"
```

## カスタマーの一覧取得

```sh
stripe customers list --limit 50
```

## カスタマーの取得

```sh
stripe customers retrieve cus_9s6XKzkNRiz8i3
```

## カスタマーの更新

```sh
stripe customers update cus_9s6XKzkNRiz8i3 -d "metadata[key]=value"
```

## イベントの再送信

```sh
stripe events resend evt_1PH9HU2eZvKYlo2CrSrLx8y1
```

## 特定の Webhook エンドポイントへ再送信

```sh
stripe events resend evt_1PH9HU2eZvKYlo2CrSrLx8y1 --webhook-endpoint=we_123456
```

## Dashboard をブラウザで開く

```sh
stripe open dashboard
```

## API リファレンスを開く

```sh
stripe open api
```

## Stripe Samples の一覧表示

```sh
stripe samples list
```

## Stripe Samples のローカルコピー作成

```sh
stripe samples create accept-a-payment
```

## 設定の確認

```sh
stripe config --list
```

## シェル補完のセットアップ（zsh）

```sh
stripe completion --shell zsh
```

## シェル補完のセットアップ（bash）

```sh
stripe completion --shell bash
```

## バージョン確認

```sh
stripe version
```

## コマンドのヘルプ表示

```sh
stripe help <command>
```

## グローバルフラグ

| フラグ | 説明 |
| --- | --- |
| `--api-key <key>` | 使用する API キーを指定 |
| `--live` | テストモードではなく本番モードでリクエスト |
| `--project-name <name>` | プロジェクト設定を指定 |
| `--log-level <level>` | ログレベル（`debug`, `info`, `warn`, `error`） |
| `--color <setting>` | カラー出力（`on`, `off`, `auto`） |
| `-s, --show-headers` | レスポンスヘッダーを表示 |
| `-c, --confirm` | 確認プロンプトをスキップ |

## 環境変数

| 変数 | 説明 |
| --- | --- |
| `STRIPE_API_KEY` | 使用する API キー |
| `STRIPE_DEVICE_NAME` | Dashboard に表示されるデバイス名 |
| `STRIPE_CLI_TELEMETRY_OPTOUT` | `1` または `true` でテレメトリーを無効化 |
| `STRIPE_NO_AUTO_UPDATE` | `1` で CLI の自動アップデートを無効化（スクリプトでインストールした場合の既定は有効） |
| `XDG_CONFIG_HOME` | 設定ファイルの場所を上書き |
