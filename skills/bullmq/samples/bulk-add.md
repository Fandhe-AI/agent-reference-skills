# Bulk Add

Add many jobs in one call to reduce roundtrips to the backend. Whether `queue.addBulk()` is atomic depends on the SDK and backend (see Notes).

```typescript
import { FlowProducer, Queue } from 'bullmq';

// 単一キューへの一括追加
const queue = new Queue('Paint');
await queue.addBulk([
  { name: 'job1', data: { color: 'blue' } },
  { name: 'job2', data: { color: 'red' } },
  { name: 'job3', data: { color: 'green' }, opts: { priority: 1 } },
]);

// Bulk add across several queues (FlowProducer.addBulk)
const flow = new FlowProducer({ connection });
const trees = await flow.addBulk([
  {
    name: 'job-1',
    queueName: 'queueName-1',
    data: { step: 'first' },
  },
  {
    name: 'job-2',
    queueName: 'queueName-2',
    data: { step: 'second' },
  },
]);
```

## Notes

- `queue.addBulk()` は単一キュー専用
- Use `FlowProducer.addBulk()` for adding jobs to several queues in one call
- `FlowProducer.addBulk()` is not all-or-nothing: a job the datastore rejects (and its children) is not added while the other flows are still added, and Node.js / Python `addBulk` does not report the rejection (details in `references/guide/flows/adding-bulks.md`)
- Bulk adding reduces roundtrips to the backend and improves throughput
- Atomicity of `queue.addBulk()`: on PostgreSQL the TypeScript, Python, .NET and Go SDKs add a batch in a single transaction; on Redis a failed bulk call must not be assumed to have added no jobs, so check the queue before retrying (v6.9.1 official page; details in `references/guide/queues/adding-bulks.md`).
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/queues/adding-bulks.md、guide/flows/adding-bulks.md (tag v6.9.1, fetched 2026-12-23)
