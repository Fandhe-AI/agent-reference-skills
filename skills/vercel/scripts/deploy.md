# Deploy

デプロイメントの作成・ビルド・ローカル開発サーバー

## Preview デプロイ（デフォルト）

プロジェクトのルートディレクトリで実行する。

```sh
vercel
```

または明示的に指定。

```sh
vercel deploy
```

> **注意**: リンク前のディレクトリで端末から引数なしの `vercel` を初めて実行すると、ログインやアップロードの前に `Upload and deploy this directory? All future vercel invocations will cause a deployment. (y/N)` と確認される（vercel@68.7.0 のリリースノート）。回答はグローバル設定の `deployWithoutCommand` に保存され、yes なら以後は確認なしでデプロイ、no なら以後は端末での `vercel` がヘルプ表示になる。CI・エージェント・非対話実行・リンク済みディレクトリでは確認なしで従来どおりデプロイされる。回答の変更は `vercel version deploy-without-command enable` / `disable`（`status` で確認）。`vercel deploy` は常にデプロイする。

## Production デプロイ

```sh
vercel --prod
```

## ローカルでビルドしてからデプロイ（ソースコード非送信）

`vercel pull` を事前に実行して最新の設定を取得しておくことを推奨。

```sh
vercel build
vercel deploy --prebuilt
```

アーカイブ圧縮してデプロイ（ファイル数が多い場合に推奨）。

```sh
vercel build
vercel deploy --prebuilt --archive=tgz
```

## Production 環境変数でローカルビルド

```sh
vercel build --prod
```

## カスタム環境にデプロイ

```sh
vercel deploy --environment=staging
```

## ビルドキャッシュを使わずに強制デプロイ

```sh
vercel --force
```

ビルドキャッシュを無効にしつつキャッシュ結果は保持する。

```sh
vercel --force --with-cache
```

## ビルドログを表示しながらデプロイ

```sh
vercel deploy --logs
```

## ドメイン自動割り当てをスキップして Production デプロイ

> **警告**: プロジェクト設定の「Auto-assign Custom Production Domains」を上書きする。後で `vercel promote` でドメイン割り当てを完了できる。

```sh
vercel --prod --skip-domain
```

## ビルド時に環境変数を渡してデプロイ

```sh
vercel --build-env KEY1=value1 --build-env KEY2=value2
```

## ランタイム環境変数を渡してデプロイ

```sh
vercel --env KEY1=value1 --env KEY2=value2
```

## デプロイ完了を待たずに終了

```sh
vercel --no-wait
```

## ローカル開発サーバーの起動

```sh
vercel dev
```

ポートを指定して起動。

```sh
vercel dev --listen 5005
```

## 既存デプロイメントの再ビルド・再デプロイ

```sh
vercel redeploy [deployment-id-or-url]
```

## デプロイメント一覧の確認

```sh
vercel list
```

プロジェクト名を指定して確認。

```sh
vercel list [project-name]
```

## デプロイメントの詳細確認

```sh
vercel inspect [deployment-id-or-url]
```

ビルドログも含めて確認。

```sh
vercel inspect [deployment-id-or-url] --logs
```

## デプロイメントの削除

> **警告**: 削除したデプロイメントは元に戻せない。

```sh
vercel remove [deployment-url]
```

稼働中のデプロイメント（有効な preview URL・本番ドメインを持つもの）を残して、プロジェクトのデプロイメントを削除。

```sh
vercel remove my-project --safe
```

プロジェクト本体と、その全デプロイメントを削除。

> **警告**: プロジェクト名を渡すと、`--safe` が無い限りプロジェクト自体が現在のスコープから消える。

```sh
vercel remove [project-name]
```

確認なしで削除（引数と同じデプロイメント ID・URL・プロジェクト名を、対象ごとに `--confirm-name` で指定して承認。`--yes` は非推奨で、エージェントは使用不可）。

```sh
vercel remove dpl_abcdef123456890 --confirm-name dpl_abcdef123456890
```

## Notes

- Source: https://vercel.com/docs/cli/remove （last verified 2026-12-24）
