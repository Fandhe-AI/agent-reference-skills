---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API check runs

Apps report CI results as check suites and check runs against a commit through Post Check Run and Batch Upsert Check Runs, and read them back through the Checks endpoints. This page defines the shared semantics.

## Signature / Usage

Write ordering is decided by `checkRun.externalUpdatedAt` at millisecond precision. Read the per-run result:

```text
outcome
results[].outcome
```

## Options / Props

`outcome` values:

| `outcome` | Meaning |
| --- | --- |
| `created` | No run existed for `(externalId, key)` in the suite; one was created. |
| `updated` | An existing run was replaced with the posted values. |
| `unchanged` | The posted values, `externalUpdatedAt` included, equal the stored run; nothing was written. |
| `ignored_stale` | The post was ignored as stale; `checkRun` carries the stored run, not the posted values. |

## Notes

- Each `(actor, key, externalId, baseSha)` reported against a commit is one suite attempt; each `(suite, key, externalId)` within it is one run attempt. A post without `baseSha` addresses the base-agnostic attempt. Reusing an `externalId` with the same base updates in place; a new `externalId` starts a new attempt and keeps the earlier as history.
- Current checks collapse in two steps: the current suite attempt per `(actor, key)` is the one whose current runs carry the newest `externalUpdatedAt` (ties: suite `createdAt`, then `id`); within it the current run per `key` is the newest `externalUpdatedAt` (ties: `createdAt`, then `id`). A cancelled attempt does not displace a passing one (passed = `completed` with `success`, `neutral`, or `skipped`).
- A post applies only when its `externalUpdatedAt` is at or after the stored value (raised to `rerequestedAt` while a re-request is outstanding). A `queued`, `in_progress`, or `failing` post cannot reopen a `completed` run at the same timestamp; a `completed` `cancelled` post cannot replace a `success`/`neutral`/`skipped` run. A stale post still returns HTTP `200` with the stored run; `updatedAt` does not move, so only `outcome` distinguishes `unchanged` from `ignored_stale`. In a batch, a stale run does not fail the batch. `checkRuns[]` on Batch Upsert is deprecated in favor of `results[]`.
- Timestamps: `externalUpdatedAt`, `startedAt`, `completedAt` more than 60 seconds in the future return `InvalidArgument` (HTTP 400); `completedAt` must not precede `startedAt`; `deadlineAt` must not be more than 24 hours ahead.
- Only a running run (`in_progress` or `failing`) expires: after `deadlineAt` a periodic sweep (about every 30 minutes by default, can change) completes it with conclusion `timed_out` and delivers `repository.check_run.completed`. A `queued` run never expires; a `completed` post clears the deadline. A timed-out run keeps its expired deadline until a re-request or a `completed` post clears it: a post that reopens it without its own `deadlineAt` gets the expired deadline back and the next sweep times it out again, so send a new `deadlineAt` to keep it open.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-24)

## Related

- [Webhooks](./api-webhooks.md)
- [Conventions](./api-conventions.md)
