# Adding Jobs in Bulk across Different Queues

異なるキューに対してジョブを 1 回の呼び出しで一括追加するパターン。Redis へのラウンドトリップを削減できる。原子性の範囲は Notes を参照。

## 基本的な使い方

`queue.addBulk` は単一キューにしか追加できないため、複数キューへの一括追加には `FlowProducer.addBulk` を使用する。

```typescript
import { FlowProducer } from 'bullmq';

const flow = new FlowProducer({ connection });

const trees = await flow.addBulk([
  {
    name: 'job-1',
    queueName: 'queueName-1',
    data: {},
  },
  {
    name: 'job-2',
    queueName: 'queueName-2',
    data: {},
  },
]);
```

子ジョブなしの個別ジョブも追加可能。

## Notes

- `queue.addBulk` は単一キュー専用。複数キューには `FlowProducer.addBulk` を使う
- The official pages disagree: this pattern page says all or none of the jobs will be added, while the flows guide says adding flows in bulk is not all-or-nothing (a rejected job and its children are not added, the others are; Node.js / Python `addBulk` does not report it, [#5191](https://github.com/taskforcesh/bullmq/issues/5191)). Do not rely on all-or-none; see [Adding flows in bulk](../guide/flows/adding-bulks.md).
- ラウンドトリップの削減によりパフォーマンスが向上する
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/patterns/adding-bulks.md (tag v6.9.1, fetched 2026-12-23).
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/flows/adding-bulks.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [Add Bulk API Reference](https://api.docs.bullmq.io/classes/v5.FlowProducer.html#addbulk)
- [./flows.md](./flows.md)
