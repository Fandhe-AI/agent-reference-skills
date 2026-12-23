# languages/go

| Name | Description | Path |
|------|-------------|------|
| Introduction (Go) | インストール、Queue / Worker の基本、Redis 接続設定、auto-pipelining、Node.js 版との違い、テスト、制限事項。 | [introduction.md](./introduction.md) |
| Queues and Jobs | ジョブの追加（`JobOptions`、`AddBulk`）、遅延・優先度、重複排除、キュー操作。 | [queues-and-jobs.md](./queues-and-jobs.md) |
| Workers | 並行数、イベント、一時停止、シャットダウン、キャンセル、再試行とバックオフ、レート制限、手動取得、`WorkerOptions`。 | [workers.md](./workers.md) |
| Queue Events | キュー全体のイベント購読、カスタムイベント、イベントストリームの切り詰め。 | [queue-events.md](./queue-events.md) |
| Flows | `FlowProducer` による親子ジョブ、子の結果の取得、失敗時のオプション、実行中の子の追加。 | [flows.md](./flows.md) |
| Job Schedulers | cron / 固定間隔の繰り返しジョブ、独自の repeat strategy、ジョブテンプレート、スケジューラの管理。 | [job-schedulers.md](./job-schedulers.md) |
| PostgreSQL | PostgreSQL バックエンドのオプション、マイグレーション、必要な権限、接続、既知の問題。 | [postgresql.md](./postgresql.md) |
