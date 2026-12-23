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
| `immediately` | `boolean` | 即時実行（非推奨: v5.19.0 以降はデフォルトで即時実行） |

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

スケジュールに関係なく、追加直後にジョブを実行します。

```typescript
await myQueue.upsertJobScheduler(
  'immediate-job',
  {
    every: 86400000, // 1日1回
    immediately: true,
  },
  {
    name: 'instant-job',
    data: { message: 'Immediate start' },
  },
);
```

`immediately` が有用なのは `pattern` スケジューラの場合。そのままでは最初のジョブが pattern に一致する最初の時刻まで待つ。`every` スケジューラの最初のジョブは常に即時に生成される。

## Notes

- バージョン 5.19.0 以降、`immediately` オプションは非推奨。新規挿入された Job Scheduler の最初の繰り返しは常に即時実行される（既存スケジューラの `upsertJobScheduler` は `every` 間隔に従う）
- `startDate` と `endDate` を組み合わせることで、特定期間のみ有効なスケジュールを設定できる
- `limit` に達した後は、そのスケジューラからジョブは生成されなくなる
- With `every`, the first job is produced as soon as the job scheduler is added (or at its `startDate`), and the following ones one interval apart: the intervals are not aligned with the clock. With the `offset` option, the jobs are instead due `offset` milliseconds after each multiple of the interval, starting with the next one.
- An `every` scheduler compares `endDate` with the current time when it schedules its next job, not with that job's due time. So it can still produce one job due after `endDate`, up to one interval later ([#5190](https://github.com/taskforcesh/bullmq/issues/5190)). The Go SDK compares the due time instead, and produces no such job.
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/job-schedulers/repeat-options.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [Job Schedulers](./job-schedulers.md)
- [Repeat Strategies](./repeat-strategies.md)
- [Manage Job Schedulers](./manage-job-schedulers.md)
