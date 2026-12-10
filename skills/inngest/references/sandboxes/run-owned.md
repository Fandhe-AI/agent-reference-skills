# Run-owned Sandboxes and snapshots

Sandboxes and snapshots your run creates are cleaned up when the run ends, however it ends.

## Signature / Usage

A Sandbox belongs to the run that created it. When the run ends, whether it completes, fails, is cancelled, or crashes, Inngest destroys the Sandboxes and snapshots the run still owns. You don't need `onFailure` handlers or stored Sandbox IDs to avoid leaks.

### Choose the owner

Set `owner` when you create a Sandbox to change which run it belongs to.

```typescript
const sb = await step.sandbox.create("scratch");
await sb.python("work", code);

const shared = await step.sandbox.create("shared", {
  owner: { runId: event.data.coordinatorRunId },
});

const base = await step.sandbox.create("long-lived", { owner: "persistent" });
```

- **Owned by this run** (lines 1-2): The default. The Sandbox is destroyed when this run ends, so the code never destroys it.

- **Owned by another run** (lines 4-6): The Sandbox lasts until that run ends. The owning run must still be active, or the call fails with `sandbox_owner_run_not_active`.

- **Persistent** (line 8): The Sandbox is kept until you destroy it.

`owner` works with `step.sandbox.create()`, `group.sandbox()`, the [runners](https://www.inngest.com/docs-markdown/sandboxes/features/run-code), and `snapshot()`.

### Snapshots

Snapshots follow the same rule. A snapshot belongs to the run that took it, and is deleted after its clones when the run ends.

```typescript
const snapshot = await sb.snapshot("prepared");

const clones = await Promise.all(
  tasks.map((task) => snapshot.clone(`clone-${task.id}`)),
);
```

A clone doesn't inherit its snapshot's owner. Each clone belongs to the run that created it, unless you set `owner`.

## Notes

- Sandboxes are experimental (imported from `inngest/experimental`; TypeScript SDK 4.25.0+); the API can change.
- `sandbox_owner_run_not_active` is raised when the run named in `owner: { runId }` is no longer active.
- Source: https://www.inngest.com/docs-markdown/sandboxes/features/run-owned (retrieved 2026-12-10)

## Related

- [Managed lifecycle](./managed-lifecycle.md)
- [Snapshots and restore](./snapshots-and-restore.md)
- [Run code](./run-code.md)
