# Ops

運用・監視・キャッシュ・プロジェクト管理

## アクティビティログの確認

```sh
vercel activity
```

全アクティビティを過去 30 日分表示。

```sh
vercel activity --all --since 30d
```

デプロイメント種別のアクティビティを過去 7 日分表示。

```sh
vercel activity --type deployment --since 7d
```

## アラートの確認

```sh
vercel alerts
```

全アラートを表示。

```sh
vercel alerts --all
```

特定プロジェクトのアラートを表示。

```sh
vercel alerts --project [project-name]
```

## キャッシュの管理

CDN キャッシュ・Runtime キャッシュ・Data キャッシュをすべてパージ。

> **警告**: キャッシュパージはグローバルに即時反映される。大量トラフィック時はオリジンへの負荷が増加する。プランによってはチームのプロジェクトが 1 つの Runtime / Data キャッシュを共有し、パージするとチームの全プロジェクトのデータが消える。

```sh
vercel cache purge
```

CDN キャッシュのみパージ。

```sh
vercel cache purge --type cdn
```

Runtime キャッシュと Data キャッシュをパージ。

```sh
vercel cache purge --type data
```

端末なしでパージする場合は、プロジェクト名を `--confirm-name` に渡して承認する（vercel@69.1.0。`--yes` は非推奨で、エージェントは使用不可）。エージェントは先に承認オプションなしで実行して影響範囲と digest を確認し、人の承認後に `--effects-digest` も渡す。

```sh
vercel cache purge --project my-app --confirm-name my-app
```

タグ指定でキャッシュを無効化（リリースノート vercel@67.0.0: 確認プロンプトも `--yes` も不要。`--yes` を渡すスクリプトは引き続き動作する）。

```sh
vercel cache invalidate --tag foo
```

タグ指定でキャッシュを強制削除。

> **警告**: `dangerously-delete` は取り消しできない破壊的操作。

```sh
vercel cache dangerously-delete --tag foo
```

端末なしの承認は `purge` と同じ（`--confirm-name`、エージェントは `--effects-digest` も）。エージェントが端末なしで実行する場合は、チームも `--scope` で明示する。

```sh
vercel cache dangerously-delete --tag blog-posts --scope my-team --project my-app --confirm-name my-app
```

## 使用量・コストの確認

`vercel billing usage`（Vercel CLI 65.11.0 以降。旧名 `vercel usage` は動作するが非推奨警告が出る）。詳細は [billing.md](./billing.md)。

```sh
vercel billing usage
```

期間を指定して確認（`--since` は `YYYY-MM-DD`・ISO 8601・相対期間（例: `7d`）、`--until` の指定には `--since` が必要）。

```sh
vercel billing usage --since 2025-01-01 --until 2025-01-31
```

過去 7 日間を確認。

```sh
vercel billing usage --since 7d
```

日別内訳で表示（`daily` / `weekly` / `monthly`）。

```sh
vercel billing usage --breakdown daily
```

プロジェクトまたはリージョン別に集計（`project` / `region`。`--breakdown` とは併用不可）。

```sh
vercel billing usage --group-by project
```

JSON 形式で出力（旧 `--format json` は非推奨）。

```sh
vercel billing usage --json
```

`--from` / `--to` は引き続き動作するが非推奨警告が出る。新規には `--since` / `--until` を使う。

## ファイアウォールの管理

ファイアウォール設定の概要確認。

```sh
vercel firewall overview
```

下書きのファイアウォール変更を本番へ公開。ターミナルでは確認プロンプトが出る。スクリプトではプロジェクト名を `--confirm-name` に渡す（名前が一致しなければ何も公開されない）。エージェントは先に承認オプションなしで実行して digest を取得し、人の承認後に `--effects-digest` も渡す。

```sh
vercel firewall publish
```

```sh
vercel firewall publish --confirm-name my-app --effects-digest "$EFFECTS_DIGEST"
```

IP ブロックの追加（下書きとして保存され、`vercel firewall publish` で公開するまで反映されない）。

```sh
vercel firewall ip-blocks block <ip>
```

リリースノート（vercel@68.0.0）: `firewall rules remove` / `rules move` / `ip-blocks block` / `ip-blocks unblock` は `--yes` に代わり、対象を指す承認 `--confirm-name <NAME>`（ルール ID、または IP アドレス / CIDR）を取る。エージェントは `--yes` で変更をステージできず `confirmation_required`（exit 2）になる。人・スクリプトでは `--yes` が非推奨警告付きで次のメジャーまで動作する。

カスタムルールの一覧表示。

```sh
vercel firewall rules list
```

攻撃モードの有効化（公開操作なしで即時反映。`--duration` は `1h`（デフォルト）/ `6h` / `24h`）。

> **警告**: 攻撃モードを有効にすると、訪問者にセキュリティチャレンジが課される（既知の正規ボットは通過）。正常なリクエストに影響が出る可能性がある。

```sh
vercel firewall attack-mode enable --duration 24h --yes
```

## Git 接続の管理

Git プロバイダーに接続。

```sh
vercel git connect
```

Git プロバイダーの切断。

```sh
vercel git disconnect
```

確認なしで切断（プロジェクト名を指定して承認。vercel@69.0.0。`--yes` は非推奨で、エージェントは使用不可。人の承認を得てから `--confirm-name` を渡す）。

```sh
vercel git disconnect --project my-app --confirm-name my-app
```

## デプロイメントの二分探索（障害調査）

```sh
vercel bisect
```

正常・異常なデプロイメントを指定して二分探索。

```sh
vercel bisect --good [deployment-url] --bad [deployment-url]
```

## Webhook の管理

Webhook 一覧の表示。

```sh
vercel webhooks list
```

Webhook の作成。

```sh
vercel webhooks create <url> --event <event>
```

Webhook の詳細確認。

```sh
vercel webhooks inspect <id>
```

Webhook の削除（確認なしで承認する場合は Webhook ID を `--confirm-name` に指定。`--yes` は非推奨で、エージェントは使用不可）。

> **警告**: Webhook を削除するとそのエンドポイントへのイベント配信が停止される。

```sh
vercel webhooks delete hook_example --confirm-name hook_example
```

## テレメトリの管理

テレメトリ収集の状態確認。

```sh
vercel telemetry status
```

テレメトリを有効化。

```sh
vercel telemetry enable
```

テレメトリを無効化。

```sh
vercel telemetry disable
```

## Notes

- Source: https://vercel.com/docs/cli/cache , https://vercel.com/docs/cli/git （承認オプションは last verified 2026-12-24）
- Source: https://vercel.com/docs/cli/release-notes (last verified 2026-12-24)
