# BullMQ Pro Batches

WorkerPro でジョブをバッチ処理する機能。複数のジョブを一度にまとめて処理することで、効率的なバルク操作が可能になる。

## 基本設定

`batch` オプションに `size` プロパティを渡してバッチ処理を有効にする:

```typescript
import { WorkerPro } from '@taskforcesh/bullmq-pro';

const worker = new WorkerPro('myQueue', async (job) => {
  const batch = job.getBatch();
  // batch 内のジョブを処理
  for (const batchedJob of batch) {
    await processJob(batchedJob);
  }
}, {
  batch: {
    size: 10,  // 一度に最大10ジョブを処理
  },
  connection,
});
```

## 高度なオプション

### minSize と timeout

バッチ処理のタイミングを制御する追加パラメータ:

```typescript
const worker = new WorkerPro('myQueue', processFn, {
  batch: {
    size: 50,
    minSize: 10,     // 最低10ジョブ集まるまで待機
    timeout: 5000,   // 最大5秒待機してから処理開始
  },
  connection,
});
```

- **minSize** - 処理開始前に最低限必要なジョブ数
- **timeout** - minSize に達しない場合の最大待機時間（ミリ秒）。タイマー満了時に利用可能なジョブを処理する

### Group affinity

By default a single batch can contain jobs from different groups. `groupAffinity` guarantees that every batch is homogeneous: it contains either all non-group jobs or all jobs from the same group. Groups are still served in round-robin order across batches.

```typescript
const worker = new WorkerPro(
  'My Queue',
  async (job: JobPro) => {
    const batch = job.getBatch();

    // Every job in this batch belongs to the same group (or none).
    const groupId = batch[0].gid;
    for (const batchedJob of batch) {
      await doSomethingWithBatchedJob(batchedJob);
    }
  },
  {
    connection,
    batch: { size: 10, groupAffinity: true },
  },
);
```

- Non-group jobs waiting in the queue are drained before any group jobs.
- If the target group has fewer jobs than `size`, or a group concurrency / rate limit is hit mid-batch, the batch is returned with fewer jobs.
- With `groupAffinity`, `minSize` applies to each group: a group is only fetched once it has at least `minSize` jobs, and a group still below it is set aside so other ready groups are served. With `timeout`, each group has its own timer based on its oldest job.
- Per-group `minSize` and `timeout` require BullMQ Pro 7.51.4 or newer. 7.51.4 checks at most 1,000 groups below `minSize` per fetch; from 7.52.0 there is no such limit.

From version 7.52.0:

- A group waiting for `minSize` is reported with the `limited` status by `getGroupStatus` and the other group getters.
- When a job is added to a waiting group, the group returns at the end of the rotation.
- The timeout counts from the timestamp of the oldest job the group had when it started waiting (a delayed or retried job counts from when it was created); a job joining an already waiting group does not make its timeout earlier.
- A rate limited group is not fetched at its timeout; it is fetched when the rate limit expires.
- A worker without `minSize` or without `groupAffinity` processes the jobs of waiting groups without waiting for `minSize`; with different `minSize` values, each worker applies its own.
- To find the oldest job of a group, at most 10,000 of its jobs are read, so a larger group below `minSize` may be fetched later than its own `timeout`.

#### Batch concurrency

`group.concurrency` limits the number of jobs of a group that are processed at the same time, not the number of batches. When it equals `batch.size`, one full batch uses all the slots of its group, so no second batch of that group starts until the first completes. A batch with fewer jobs leaves slots free, so a second batch of the same group can start; do not rely on this setting for mutual exclusion. Batches from different groups can still run in parallel across workers.

```typescript
const batchSize = 10;
const worker = new WorkerPro(
  'My Queue',
  async (job: JobPro) => {
    const batch = job.getBatch();
    await processBatch(batch);
  },
  {
    connection,
    batch: { size: batchSize, groupAffinity: true },
    group: { concurrency: batchSize },
  },
);
```

## ジョブの個別失敗処理

デフォルトでは例外がスローされるとバッチ内の全ジョブが失敗する。`setAsFailed` メソッドで個別にジョブを失敗させることが可能:

```typescript
const worker = new WorkerPro('myQueue', async (job) => {
  const batch = job.getBatch();
  for (const batchedJob of batch) {
    try {
      await processJob(batchedJob);
    } catch (err) {
      batchedJob.setAsFailed(err);
    }
  }
}, {
  batch: { size: 10 },
  connection,
});
```

## イベント管理

バッチジョブは内部的にダミージョブでラップされる。Worker レベルのイベントリスナーはバッチコンテナのイベントを受信する:

```typescript
worker.on('completed', async (job) => {
  const batch = job.getBatch();
  // batch 内の個別ジョブにアクセス
});
```

個別ジョブのイベント監視には `QueueEventsPro` を使用する。

## Notes

- バッチサイズは通常 10〜50 が推奨。大きなバッチはサイズに比例したオーバーヘッドが発生する
- `groupAffinity` を使わない場合のみ、`minSize` と `timeout` は Groups と非互換（Worker は `minSize` を無視し、取得可能なジョブだけをバッチ化する）
- 以下の機能はバッチ処理で未サポート:
  - 動的レート制限
  - 手動ジョブ処理
  - 動的ジョブ遅延
- Corrected from the official docs: the page says that `group.concurrency` equal to `batch.size` ensures one batch per group at a time. Its own reasoning covers full batches only, the same page says that batches can have fewer jobs than `size`, and the [groups concurrency page](https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/bullmq-pro/groups/concurrency.md) defines the limit as a number of jobs per group.
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/bullmq-pro/batches.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [./groups/README.md](./groups/README.md) - Groups 機能
- [./observables/README.md](./observables/README.md) - Observables 機能
