# Crons

Cron Jobs の追加・一覧・手動トリガー（beta）

## Cron Job の一覧表示

デフォルトサブコマンド（`vercel crons` のみでも同じ）。

```sh
vercel crons list
```

JSON 形式で出力。

```sh
vercel crons list --json
```

## Cron Job の追加

対話形式で `vercel.json` に追加。

```sh
vercel crons add
```

パスとスケジュールを指定して追加。

```sh
vercel crons add --path /api/cron --schedule "0 10 * * *"
```

## Cron Job の手動トリガー

デプロイ済みの Cron Job を即時実行（テスト用）。事前に `vercel deploy --prod` 等で `vercel.json` をデプロイしておく必要がある。

```sh
vercel crons run /api/cron
```

## Notes

- Cron Jobs はレガシー機能で、Schedules（public beta）へ移行予定。既存ジョブは 2027-06-30 以降、Schedules の GA 後に自動移行（対応不要、`crons` キーと `vercel crons` は引き続き利用可）。早期に手動移行する場合は `crons` を `schedules` へ置き換え、`"requestMethod": "GET"` を指定。Cron Jobs を無効にしていても新しい本番の schedule は有効な状態で始まるため、止めておくジョブは移さない（[vercel-json.md](../references/configuration/vercel-json.md) 参照）
- Source: https://vercel.com/docs/cli/crons (last verified 2026-12-24)
- Source: https://vercel.com/docs/schedules/migrate-from-cron-jobs (last verified 2026-12-24)
- Source: https://vercel.com/changelog/vercel-cron-jobs-will-migrate-to-schedules (last verified 2026-12-24)
