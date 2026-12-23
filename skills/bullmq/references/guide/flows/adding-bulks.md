# Adding Flows in Bulk

`FlowProducer.addBulk()` を使用して、複数のフローを 1 回の呼び出しで追加できます。全ジョブはまとめてデータストアへ送られ（Redis では 1 トランザクション）、ラウンドトリップ回数が削減されます。ただし全件か 0 件かの操作ではありません（Notes 参照）。

## 基本的な使い方

```typescript
import { FlowProducer } from 'bullmq';

const flow = new FlowProducer({ connection });

const trees = await flow.addBulk([
  {
    name: 'root-job-1',
    queueName: 'rootQueueName-1',
    data: {},
    children: [
      {
        name,
        data: { idx: 0, foo: 'bar' },
        queueName: 'childrenQueueName-1',
      },
    ],
  },
  {
    name: 'root-job-2',
    queueName: 'rootQueueName-2',
    data: {},
    children: [
      {
        name,
        data: { idx: 1, foo: 'baz' },
        queueName: 'childrenQueueName-2',
      },
    ],
  },
]);
```

## Notes

- Adding flows in bulk is not all-or-nothing: a job that the datastore rejects, for example a root job whose `parent` doesn't exist, is not added (nor are its children), while the jobs of the other flows are still added: nothing is rolled back. The exception is Go on PostgreSQL, which adds the flows in one database transaction and rolls it back, so none of them is added.
- The Node.js and Python SDKs don't report such a rejection yet: `addBulk` resolves as if every job had been added ([#5191](https://github.com/taskforcesh/bullmq/issues/5191)).
- 大量のフローを追加する場合、個別の `add()` 呼び出しよりも高速です
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/flows/adding-bulks.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [./flows.md](./flows.md) — FlowProducer の基本
- [./get-flow-tree.md](./get-flow-tree.md) — フローツリーの取得
