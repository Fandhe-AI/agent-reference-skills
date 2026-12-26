# Connect

Vercel Connect コネクタの作成・接続・トークン取得

## コネクタの作成

サービス名（`slack`, `notion`, `okta` 等）または OAuth / MCP サーバーの URL（例: `mcp.linear.app`）を指定して作成。サービス名は `vercel connect discover` で探せる。

```sh
vercel connect create slack
```

名前・webhook トリガー転送を指定して作成。

```sh
vercel connect create slack --name my-bot --triggers
```

## コネクタの一覧表示

リンク中のプロジェクトに紐づくコネクタのみ表示。

```sh
vercel connect list
```

チーム内の全コネクタを表示。

```sh
vercel connect list --all-projects
```

種別・サービス名で絞り込み。

```sh
vercel connect list --type slack --service mcp.linear.app
```

## ランタイムトークンの取得

ユーザートークンを取得（デフォルト）。

```sh
vercel connect token scl_abc123
```

アプリトークンを取得。

```sh
vercel connect token scl_abc123 --subject app
```

## プロジェクトへの接続（アタッチ）

デフォルトで production / preview / development の全環境にアタッチ。

```sh
vercel connect attach scl_abc123
```

環境を指定してアタッチ。

```sh
vercel connect attach scl_abc123 -e production -e preview
```

webhook トリガー転送先としても登録。

```sh
vercel connect attach scl_abc123 --triggers
```

## プロジェクトの切断（デタッチ）

```sh
vercel connect detach scl_abc123
```

## コネクタのブランディング更新

```sh
vercel connect update scl_abc123 --icon ./logo.png --background-color '#1A2B3C'
```

## コネクタの削除

> **警告**: `delete` は取り消しできない。プロジェクトが接続中の場合は `--disconnect-all` で先に全プロジェクトを切断する必要がある。

```sh
vercel connect delete scl_abc123
```

接続中の全プロジェクトを切断してから確認なしで削除（人が用意したスクリプト向け）。

```sh
vercel connect delete scl_abc123 --disconnect-all --confirm-name scl_abc123
```

エージェントは、先に承認オプションなしで実行してプレビューを得る（何も変更されず、終了コード 2 で止まる）。

```sh
vercel connect delete scl_abc123 --disconnect-all
```

人がプレビューを確認して承認した後、プレビューの digest を `EFFECTS_DIGEST` に設定して実行する。接続中のプロジェクトがある削除では digest が必須で、プロジェクトの一覧が変わっていると削除せずに止まる。

Adapted (not in the official docs): the official `--disconnect-all` example with `--effects-digest` added, as the options table requires for agents.

```sh
vercel connect delete scl_abc123 --disconnect-all --confirm-name scl_abc123 --effects-digest "$EFFECTS_DIGEST"
```

## トリガーの有効化・無効化

既存コネクタのトリガーを有効化（`--trigger-input` は `@<path>` でファイル、`@-` で stdin）。

```sh
vercel connect update scl_abc123 --triggers --trigger-input @triggers.json
```

トリガーを無効化し、トリガーの設定データを消去（`--triggers` とは併用不可）。

```sh
vercel connect update scl_abc123 --no-triggers
```

## ダッシュボードで開く

```sh
vercel connect open scl_abc123
```

## コネクタ作成リクエスト

コネクタを作れる人の承認を求めるリクエストを扱う。承認してもコネクタは作られない（ダッシュボードでリクエストから作成する）。

```sh
vercel connect requests list --status pending
vercel connect requests inspect cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718
vercel connect requests create --name linear --data @manifest.json --project my-app --reason "Triage support issues"
vercel connect requests approve cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718 --revision sha256:9b1e4f07
vercel connect requests reject cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718 --reason "Use the shared Linear connector"
vercel connect requests withdraw cdr_3f2a9c1e-8b4d-4e6f-a1b2-c3d4e5f60718
```

秘密情報は `--data @<path>` / `@-` で渡し、シェル履歴に残さない（`create.body` の暗号化フィールドのみに入れる）。

## Notes

- `vercel@68.7.0` 以降、`connect delete` / `detach` / `revoke-tokens` の `--yes` は非推奨。承認は `--confirm-name`（`delete` / `revoke-tokens` はコネクタ ID、`detach` はプロジェクト名）で指定し、エージェントは人の承認後にのみ渡す。プレビューに effects digest があれば `--effects-digest` も必要（`delete --disconnect-all` と `revoke-tokens --all-tokens`）
- Adapted: the `--effects-digest` example extends the official `--disconnect-all` example
- Source: https://vercel.com/docs/cli/release-notes (vercel@68.7.0, fetched 2026-12-24)
- `vercel@68.3.0` で `vercel connect requests`（list / inspect / create / approve / reject / withdraw）が追加された。引数と例は公式ページ（https://vercel.com/docs/cli/connect、2026-12-26 取得）に掲載
- Source: https://vercel.com/docs/cli/connect (fetched 2026-12-26)
