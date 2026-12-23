# BullMQ — Repeat Options

すべての Job Scheduler で使用可能な繰り返しオプションについて解説します。これらのオプションで繰り返しの開始・終了日時、回数制限、即時実行などを制御できます。

## オプション一覧

| Name | Type | Description |
|------|------|-------------|
| `every` | `number` | 繰り返し間隔（ミリ秒） |
| `pattern` | `string` | cron 式 |
| `startDate` | `Date` | スケジュール開始日。この日以降からジョブが生成される |
| `endDate` | `Date` | スケジュール終了日（`every` では終了後のジョブが 1 件生成されうる。Notes 参照） |
| `limit` | `number` | 最大繰り返し回数。この回数に達すると以降のジョブは生成されない |
| `immediately` | `boolean` | `pattern` の最初のジョブを即時実行する。`every` では効果がない（v5.19.0 以降の扱いは Notes 参照） |

## Start Date（開始日）

将来の日付を指定し、その日からスケジュールを開始します。

```typescript
const { Queue } = require('bullmq');
const connection = { host: 'localhost', port: 6379 };
const myQueue = new Queue('my-dated-jobs', { connection });

await myQueue.upsertJobScheduler(
  'start-later-job',
  {
    every: 60000, // every minute
    startDate: new Date(Date.now() + 24 * 60 * 60 * 1000), // start in 24 hours
  },
  {
    name: 'timed-start-job',
    data: { message: 'Starting later' },
  },
);
```

## End Date（終了日）

ジョブの繰り返しを終了する日を指定します。

```typescript
await myQueue.upsertJobScheduler(
  'end-soon-job',
  {
    every: 60000, // every minute
    endDate: new Date(Date.now() + 7 * 24 * 60 * 60 * 1000), // end in 7 days
  },
  {
    name: 'timed-end-job',
    data: { message: 'Ending soon' },
  },
);
```

## Limit（回数制限）

繰り返し回数を制限します。count がこの制限に達すると、それ以上のジョブは生成されません。

```typescript
await myQueue.upsertJobScheduler(
  'limited-job',
  {
    every: 10000, // 10秒ごと
    limit: 10,    // 最大10回
  },
  {
    name: 'limited-execution-job',
    data: { message: 'Limited runs' },
  },
);
```

## Immediately（即時実行）

`pattern` スケジューラで、pattern に一致する時刻を待たずに、追加直後に最初のジョブを実行します。2 回目以降は pattern に従います。

Adapted (not in the official docs): the schedule uses `pattern` instead of `every: 86400000`, because `immediately` has no effect with `every`.

```typescript
await myQueue.upsertJobScheduler(
  'immediate-job',
  {
    pattern: '0 0 0 1 * *', // 毎月1日の0時0分0秒（先頭の秒は省略可）
    immediately: true, // execute the first one immediately
  },
  {
    name: 'instant-job',
    data: { message: 'Immediate start' },
  },
);
```

`immediately` を付けない `pattern` スケジューラの最初のジョブは、pattern に一致する最初の時刻まで待つ。`every` スケジューラの最初のジョブは常に即時に生成される。

## Notes

- 公式ページの記述は食い違っている。末尾の hint は「v5.19.0 以降 `immediately` は非推奨で、新規スケジューラの最初の繰り返しは常に即時」とし、本文は「`pattern` では有用」とする。v6.9.1 の実装では、`every` の最初のジョブは指定なしで即時（`startDate` があればその時刻）になり、`pattern` は `immediately` を付けた場合だけ即時になる。既存スケジューラへの `upsertJobScheduler` は、`every` の場合は即時実行にならず間隔に従う
- Adapted from the official docs: the official `immediately` example uses `every: 86400000`. BullMQ 6.9.1 ignores `immediately` there and prints a warning ("Using option immediately with every does not affect the job's schedule"). The example here follows the monthly case that the page describes. `immediately` and `startDate` cannot be combined; BullMQ throws an error.
- `startDate` と `endDate` を組み合わせることで、特定期間のみ有効なスケジュールを設定できる
- `limit` に達した後は、そのスケジューラからジョブは生成されなくなる
- With `every`, the first job is produced as soon as the job scheduler is added (or at its `startDate`), and the following ones one interval apart: the intervals are not aligned with the clock. With the `offset` option, the jobs are instead due `offset` milliseconds after each multiple of the interval, starting with the next one.
- An `every` scheduler compares `endDate` with the current time when it schedules its next job, not with that job's due time. So it can still produce one job due after `endDate`, up to one interval later ([#5190](https://github.com/taskforcesh/bullmq/issues/5190)). The Go SDK compares the due time instead, and produces no such job.
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/job-schedulers/repeat-options.md (tag v6.9.1, fetched 2026-12-23).
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/src/classes/job-scheduler.ts (tag v6.9.1, fetched 2026-12-24).

## Related

- [Job Schedulers](./job-schedulers.md)
- [Repeat Strategies](./repeat-strategies.md)
- [Manage Job Schedulers](./manage-job-schedulers.md)
