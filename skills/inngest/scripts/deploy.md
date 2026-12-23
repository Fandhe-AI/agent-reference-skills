# Deploy

Inngest アプリの本番環境へのデプロイと同期。

## アプリの手動同期（REST API）

> **警告**: 本番環境に反映されます。コードの最新バージョンがホスティング先にデプロイ済みであることを確認してから実行してください。

```sh
curl -X POST "https://api.inngest.com/v2/apps/$APP_ID/syncs" \
  -H "Authorization: Bearer $INNGEST_API_KEY" \
  -d "{\"url\": \"$APP_URL\"}"
```

- `$INNGEST_API_KEY`: Inngest ダッシュボードで取得した API キー
- `$APP_URL`: アプリの Inngest エンドポイント（例: `https://my-app.com/api/inngest`）
- `$APP_ID`: `Inngest` クライアントの `id` に設定した値

## Vercel へのデプロイ

Inngest 公式 Vercel インテグレーションを使用することで自動的に同期される。追加の CLI コマンドは不要。

設定が必要な環境変数（Vercel プロジェクト設定に追加）:

```sh
# Inngest ダッシュボードから取得して設定する
INNGEST_SIGNING_KEY=signkey-prod-...
INNGEST_EVENT_KEY=...
# カスタムドメインを使用する場合のみ設定
INNGEST_SERVE_ORIGIN=https://your-custom-domain.com
```

## Inngest compute へのデプロイ（`inngest deploy`）

early access で、一部の新規アカウントのみ利用可。実行するのは Inngest 関数だけで、公開 URL は無い。CLI 1.57.0 以上と Docker が必要（`secrets` は CLI 1.59.0 以上）。詳細は [compute-reference.md](../references/platform/compute-reference.md)。

> **警告**: ログインに紐づく環境（既定は Production）へ反映され、アプリの前のバージョンを置き換える。

```bash
npx inngest-cli@latest deploy
```

`inngest.toml` に複数のアプリがある場合は名前を指定する。`--` 以降は `docker build` に渡る。シークレットの値を build 引数で渡さない（イメージに残る）。

```bash
npx inngest-cli@latest deploy jobs worker
```

全環境にアクセス可能なログインでは、環境を指定する。

```bash
INNGEST_ENV=production npx inngest-cli@latest deploy
```

非対話環境では、先に人がログインを承認する。`--insecure-storage`（平文ファイルへの保存）は信頼できる環境に限る。

```bash
npx inngest-cli@latest login --no-browser
```

## 出典

- https://www.inngest.com/docs-markdown/durable-execution/deploying-functions/inngest-compute/reference （取得日 2026-12-24）
