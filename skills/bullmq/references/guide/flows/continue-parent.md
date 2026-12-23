# Continue Parent

`continueParentOnFailure` オプションにより、子ジョブが失敗した場合に親ジョブを即座に処理開始できます。`removeUnprocessedChildren` メソッドで未処理の子ジョブを動的にクリーンアップし、`getIgnoredChildrenFailures()` で失敗原因を判別できます。(v5.58.0 以降)

## continueParentOnFailure

```typescript
const { FlowProducer } = require('bullmq');
const flow = new FlowProducer({ connection });

const originalTree = await flow.add({
  name: 'root-job',
  queueName: 'topQueueName',
  data: {},
  children: [
    {
      name: 'child-job-1',
      data: { idx: 0, foo: 'bar' },
      queueName: 'childrenQueueName',
      opts: { continueParentOnFailure: true },
    },
    {
      name: 'child-job-2',
      data: { idx: 1, foo: 'baz' },
      queueName: 'childrenQueueName',
    },
    {
      name: 'child-job-3',
      data: { idx: 2, foo: 'qux' },
      queueName: 'childrenQueueName',
    },
  ],
});
```

子ジョブに `continueParentOnFailure: true` を設定すると、その子が失敗した時点で親ジョブは wait リストへ移り、処理されます（他の子ジョブがまだ処理中でも）。

## removeUnprocessedChildren

未処理（waiting または delayed 状態）の子ジョブをすべて削除します:

```typescript
await job.removeUnprocessedChildren();
```

| 対象 | 説明 |
|------|------|
| 削除される | waiting, delayed 状態の子ジョブ |
| 削除されない | active, completed, failed 状態の子ジョブ |

## getIgnoredChildrenFailures

失敗した子ジョブの job key（Redis では `<prefix>:<queueName>:<jobId>`）とエラーメッセージのマッピングを取得します。deprecated の `getFailedChildrenValues()` を置き換えるメソッドです:

```typescript
const failedChildren = await job.getIgnoredChildrenFailures();
```

失敗した子がない場合は空オブジェクトを返します。

## 親 Worker での分岐処理（定義と Processor の全体例）

```typescript
const { FlowProducer } = require('bullmq');
const flow = new FlowProducer({ connection });

// Define the flow
const originalTree = await flow.add({
  name: 'root-job',
  queueName: 'topQueueName',
  data: {},
  children: [
    {
      name: 'child-job-1',
      data: { idx: 0, foo: 'bar' },
      queueName: 'childrenQueueName',
      opts: { continueParentOnFailure: true }, // Parent processes if this child fails
    },
    {
      name: 'child-job-2',
      data: { idx: 1, foo: 'baz' },
      queueName: 'childrenQueueName',
    },
    {
      name: 'child-job-3',
      data: { idx: 2, foo: 'qux' },
      queueName: 'childrenQueueName',
    },
  ],
});

// Processor for the parent job
const processor = async job => {
  // Check if any children failed
  const failedChildren = await job.getIgnoredChildrenFailures();
  const hasFailedChildren = Object.keys(failedChildren).length > 0;

  if (hasFailedChildren) {
    // Path 1: A child failed, triggering continueParentOnFailure
    console.log(
      `Parent job ${job.name} triggered by child failure(s):`,
      failedChildren,
    );

    // Remove unprocessed children
    await job.removeUnprocessedChildren();
    console.log('Unprocessed child jobs have been removed.');

    // Additional cleanup or error handling can go here
  } else {
    // Path 2: All children completed successfully
    console.log(
      `Parent job ${job.name} processing after all children completed successfully.`,
    );

    // Proceed with normal parent logic (e.g., aggregating results)
  }
};
```

## Notes

- `continueParentOnFailure` moves the parent to the wait list, to be processed, as soon as a child with this option fails (by default the parent waits for all children).
- `removeUnprocessedChildren` は active, completed, failed 状態のジョブには影響しません
- ファイルアップロードなど、1つの失敗で残りを中止すべきワークフローに適しています
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/flows/continue-parent.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [./flows.md](./flows.md) — FlowProducer の基本
- [./fail-parent.md](./fail-parent.md) — 子失敗時の親の失敗
- [./remove-dependency.md](./remove-dependency.md) — 依存関係の削除
