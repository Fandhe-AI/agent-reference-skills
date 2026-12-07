---
source: https://antigravity.google/docs/sdk/lifecycle
---

# Background triggers

Triggers in `google.antigravity.triggers` are long-lived `async def` functions that run concurrently as background `asyncio` tasks for the duration of an `async with Agent(config)` session. Each receives a `triggers.TriggerContext` and calls `await ctx.send(content: str)` to push notifications into the active agent connection.

## Signature / Usage

### Periodic (`triggers.every`)

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig, triggers


async def poll_queue(ctx: triggers.TriggerContext) -> None:
    # Replace with an async health check or queue poll
    await ctx.send("[ALERT] Queue depth exceeded 500 messages on payments-worker.")


config = LocalAgentConfig(
    system_instructions="Track incoming system alerts and summarize them on request.",
    triggers=[triggers.every(60.0, poll_queue)],
)
```

### File changes (`triggers.on_file_change`)

```bash
pip install watchfiles
```

```python
async def handle_docs_edit(
    ctx: triggers.TriggerContext,
    changes: Sequence[triggers.FileChange],
) -> None:
    modified = [
        c.path
        for c in changes
        if c.kind in (triggers.FileChangeKind.ADDED, triggers.FileChangeKind.MODIFIED)
        and c.path.endswith(".py")
    ]
    if modified:
        joined = ", ".join(modified)
        await ctx.send(f"Check docstrings in updated Python files: {joined}")


config = LocalAgentConfig(
    workspaces=["./src"],
    triggers=[triggers.on_file_change("./src", handle_docs_edit)],
)
```

### Custom (`@triggers.trigger`)

```python
def make_queue_trigger(queue: asyncio.Queue[str]) -> triggers.Trigger:
    @triggers.trigger
    async def queue_listener(ctx: triggers.TriggerContext) -> None:
        try:
            while True:
                event = await queue.get()
                await ctx.send(f"[CI EVENT] {event}")
        finally:
            # Runs automatically when the Agent context exits and cancels tasks
            pass

    return queue_listener
```

## Options / Props

| Symbol | Description |
| --- | --- |
| `triggers.every(interval_seconds: float, callback)` | Runs `await callback(ctx)` repeatedly on a fixed interval (`interval_seconds` must be positive, or `ValueError`). Sleeps one full interval before the first invocation. |
| `triggers.on_file_change(path: str \| pathlib.Path, callback)` | Watches a file or directory and calls `await callback(ctx, changes)` with a `Sequence[triggers.FileChange]`. |
| `@triggers.trigger` | Decorates an `async def` accepting a single `TriggerContext` argument (raises `ValueError` at decoration time if synchronous or not one parameter). |
| `triggers.FileChange` | Frozen model: `change.kind` (`triggers.FileChangeKind`: `ADDED = "added"`, `MODIFIED = "modified"`, `DELETED = "deleted"`) and `change.path` (absolute path string). |

## Notes

- `triggers.on_file_change` lazily imports `watchfiles`; only projects using it need it installed.
- `TriggerRunner` starts all registered triggers concurrently when `async with Agent(config)` enters and cancels every running trigger task on exit. `asyncio.CancelledError` propagates into each trigger so `try...finally` cleanup runs. Any other unhandled exception is logged and stops only that trigger (no auto-restart, no effect on siblings or the `Agent`); wrap recoverable failures in your own `try...except`.
- Register via `LocalAgentConfig(triggers=[...])`. Sample: `triggers.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/lifecycle (retrieved 2026-12-07)

## Related

- [hooks.md](./hooks.md)
- [reference-policy-hooks-triggers.md](./reference-policy-hooks-triggers.md)
