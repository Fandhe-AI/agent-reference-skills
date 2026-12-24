# Concurrency pool

A worker's `concurrency` option limits only the jobs of that worker. A `ConcurrencyPool` (BullMQ Pro 7.51.0+) adds a limit for all the workers that share it: they never process more than the pool's `max` jobs at the same time, even when they consume different queues. This is useful when the jobs of several queues compete for the same resources.

## Signature / Usage

```typescript
import { ConcurrencyPool, WorkerPro } from '@taskforcesh/bullmq-pro';

const pool = new ConcurrencyPool({ max: 20 });

const emails = new WorkerPro('emails', processEmail, {
  connection,
  concurrency: 10,
  concurrencyPool: pool,
});
const reports = new WorkerPro('reports', processReport, {
  connection,
  concurrency: 10,
  concurrencyPool: pool,
});
const images = new WorkerPro('images', processImage, {
  connection,
  concurrency: 10,
  concurrencyPool: pool,
});

// At most 20 jobs are processed at the same time in this process,
// and at most 10 of them by each worker.
```

Change the limit at runtime:

```typescript
pool.max = 30;
```

Monitor how the pool is used:

```typescript
console.log(pool.active); // slots in use
console.log(pool.waiting); // workers waiting for a free slot
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `max` | `number` | Maximum jobs processed at the same time by the workers of the pool. Integer greater than 0; can be changed at any time |
| `concurrencyPool` | `ConcurrencyPool` | Worker option that attaches the worker to the pool |
| `active` | `number` | Slots in use |
| `waiting` | `number` | Workers waiting for a free slot |

## Notes

- The pool lives in memory, so it coordinates the workers of a single process. Every process creates its own pool.
- Each worker keeps its own `concurrency` limit. A worker takes a slot before it moves a job to active, so jobs that cannot be processed yet stay in Redis and remain available to other processes.
- When the pool is full, the workers waiting for a slot are served in turn.
- A batch counts as one slot.
- Group concurrency, rate limits and the other worker options work as usual within the pool.
- The pool works with sandboxed processors. A worker created without a processor (manual fetching) ignores it.
- When `max` is lowered, running jobs are not interrupted: no new job starts until the active count goes below the new limit.
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/bullmq-pro/concurrency-pool.md (tag v6.9.1, fetched 2026-12-23).
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/bullmq-pro/changelog.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [Batches](./batches.md)
- [Group concurrency](./groups/concurrency.md)
- [Group rate limiting](./groups/rate-limiting.md)
- [Global concurrency](../guide/queues/global-concurrency.md)
