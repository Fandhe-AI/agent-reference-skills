# Removing Jobs

`Queue` provides three methods to remove jobs from a queue: `drain`, `clean` and `obliterate`. Each targets different jobs and behaves differently.

## Signature / Usage

### Drain

Removes all waiting and prioritized jobs, and the delayed ones when asked to (see below), but not active, waiting-children, completed or failed jobs.

```typescript
import { Queue } from 'bullmq';

const queue = new Queue('paint');

await queue.drain();
```

```typescript
import { Queue } from 'bullmq';

const queue = new Queue('paint');

// Also drain delayed jobs
await queue.drain(true);
```

### Clean

Removes jobs in a specific state that are older than a grace period. Returns the IDs of the deleted jobs.

```typescript
const deletedJobIds = await queue.clean(
  60000, // jobs older than 1 minute
  1000, // remove at most 1000 jobs
  'paused',
);
```

### Obliterate

Removes the queue and all its related data. By default active jobs are preserved.

```typescript
await queue.obliterate();

// force removal including active jobs
await queue.obliterate({ force: true });
```

## Options / Props

`clean(grace, limit, type)` parameters:

| Name | Type | Description |
|------|------|-------------|
| `grace` | `number` | Grace period in milliseconds; jobs at least this old are targeted |
| `limit` | `number` | Maximum number of jobs to remove in one call |
| `type` | `string` | Job state to target (`completed`, `failed`, `paused`, `delayed`, `wait`) |

## Notes

- All three methods take parent/child relationships across different queues into account. On Redis, parent jobs in queues different from the one being obliterated either stay in waiting-children if they have pending children in other queues, or are moved to wait. On PostgreSQL, obliterate does not release them yet, so they stay in waiting-children ([#5189](https://github.com/taskforcesh/bullmq/issues/5189)).
- `drain` empties the queue but does not delete the queue itself; use `obliterate` to delete the queue as a whole.
- `clean` uses the grace period to protect recent jobs while removing older ones.
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/queues/removing-jobs.md (tag v6.9.1, fetched 2026-12-23).

## Related

- [Queues](./queues.md)
- [Removing jobs (single job)](../jobs/removing-jobs.md)
- [Removing jobs (official, v6.9.1)](https://docs.bullmq.io/guide/queues/removing-jobs)
- [Drain API Reference](https://docs.bullmq.io/api/classes/v6.Queue.html#drain)
- [Clean API Reference](https://docs.bullmq.io/api/classes/v6.Queue.html#clean)
- [Obliterate API Reference](https://docs.bullmq.io/api/classes/v6.Queue.html#obliterate)
