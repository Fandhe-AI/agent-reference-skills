# Job Ids

BullMQ はデフォルトで一意なジョブ ID を自動生成するが、`jobId` オプションでカスタム ID を指定することも可能。カスタム ID は重複排除やべき等性の実装に利用できる。

## 基本的な使い方

```typescript
import { Queue } from 'bullmq';

const queue = new Queue('my-queue');

// カスタム ID を指定
await queue.add('my-job', { foo: 'bar' }, { jobId: 'custom-id-123' });
```

## 重複排除

同じ `jobId` のジョブが既にキューに存在する場合、新しいジョブは無視され `duplicated` イベントが発行される。

```typescript
await queue.add('my-job', { data: 1 }, { jobId: 'unique-1' });
await queue.add('my-job', { data: 2 }, { jobId: 'unique-1' }); // 無視される

// QueueEvents で重複を検知
const queueEvents = new QueueEvents('my-queue');
queueEvents.on('duplicated', ({ jobId }) => {
  console.log(`Job ${jobId} was duplicated`);
});
```

## Notes

- ジョブ ID にコロン `:` を含めることはできない（内部的にセパレータとして使用）
- `removeOnComplete` / `removeOnFail` で削除されたジョブの ID は再利用可能
- Jobs that are still kept do count as duplicates, and that includes failed jobs. With the default `removeOnFail: false`, a job that failed keeps its id, so adding a job with the same id again is ignored. To run it again, call `retry()` on the existing job (see [Retrying failing jobs](./retrying-jobs.md)), or remove it before adding it.
- カスタム ID を使う場合、一意性の管理はアプリケーション側の責任
- Flow 内のジョブに `jobId` を指定する場合もコロン制約に注意
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/jobs/job-ids.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [Deduplication](./deduplication.md)
- [Auto-removal of jobs](../queues/auto-removal-of-jobs.md)
- [Jobs](./jobs.md)
