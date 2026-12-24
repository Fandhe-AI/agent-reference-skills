# Get Flow Tree

`FlowProducer.getFlow()` メソッドを使用して、ジョブとそのすべての子・孫ジョブをツリー構造として取得できます。大規模なフローの可視化やデバッグに有用です。

## 基本的な使い方

```typescript
const flow = new FlowProducer({ connection });

const originalTree = await flow.add({
  name: 'root-job',
  queueName: 'topQueueName',
  data: {},
  children: [
    {
      name,
      data: { idx: 0, foo: 'bar' },
      queueName: 'childrenQueueName',
      children: [
        {
          name,
          data: { idx: 4, foo: 'baz' },
          queueName: 'grandchildrenQueueName',
        },
      ],
    },
    {
      name,
      data: { idx: 2, foo: 'foo' },
      queueName: 'childrenQueueName',
    },
    {
      name,
      data: { idx: 3, foo: 'bis' },
      queueName: 'childrenQueueName',
    },
  ],
});

const { job: topJob } = originalTree;

const tree = await flow.getFlow({
  id: topJob.id,
  queueName: 'topQueueName',
});

const { children, job } = tree;
```

各 `child` は `job` プロパティを持ち、さらに子がある場合は `children` プロパティも持ちます。

## ページネーション（depth / maxChildren）

大量の子ジョブがある場合、取得を制限できます:

```typescript
const limitedTree = await flow.getFlow({
  id: topJob.id,
  queueName: 'topQueueName',
  depth: 2, // the root and its first level of children
  maxChildren: 2, // about 2 children of each status per node
});

const { children, job } = limitedTree;
```

| Name | Type | Description |
|------|------|-------------|
| id | string | ルートジョブの ID |
| queueName | string | ルートジョブのキュー名 |
| depth | number | 取得するツリーの階層数（root を含む。`1` は root のみ、子までは `2`） |
| maxChildren | number | 子の種別（processed / unprocessed / failed / ignored）ごとの上限。Redis では `COUNT` のヒント。Rust はノードごとの子の総数の上限 |

## Notes

- 各 `child` オブジェクトは `job` プロパティを持ち、子がある場合は `children` プロパティも含まれます
- `depth` と `maxChildren` を適切に設定して、大規模フローでのパフォーマンス問題を回避してください
- `depth` counts the levels of the tree, the root included: `depth: 1` returns only the root job. In Rust, `depth` counts the levels below the root.
- `maxChildren` limits each group of children separately. On Redis, for groups scanned with `SSCAN`/`HSCAN`, it is only a `COUNT` hint: small groups are returned whole, so a node may get more children than `maxChildren`. Rust caps the total number of children per node at `max_children`.
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/flows/get-flow-tree.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [./flows.md](./flows.md) — FlowProducer の基本
- [./adding-bulks.md](./adding-bulks.md) — 複数フローの一括追加
