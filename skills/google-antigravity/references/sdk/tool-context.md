---
source: https://antigravity.google/docs/sdk/tools
---

# ToolContext (session state for custom tools)

Add a parameter annotated as `ToolContext` to any custom tool to share per-conversation state across tool calls and turns. `ToolRunner` injects the session's `ToolContext` at execution time and strips the parameter from the model-facing schema.

## Signature / Usage

```python
from google.antigravity import Agent, LocalAgentConfig, ToolContext


def record_inventory(sku: str, delta: int, ctx: ToolContext) -> str:
    """Adjusts the running inventory count for an SKU.

    Args:
        sku: Product SKU identifier.
        delta: Signed quantity change to apply.
    """
    # Single-key atomic update
    call_count = ctx.update_state("calls", lambda n: n + 1, default=0)

    # Multi-key critical section guarded by the reentrant lock
    with ctx:
        counts = dict(ctx.get_state("counts", {}))
        counts[sku] = counts.get(sku, 0) + delta
        ctx.set_state("counts", counts)
        ctx.set_state("last_sku", sku)

    return (
        f"[session={ctx.conversation_id} call #{call_count}] "
        f"{sku} total is now {counts[sku]}."
    )


config = LocalAgentConfig(tools=[record_inventory])
```

## Options / Props

| Member | Signature | Description |
| --- | --- | --- |
| `conversation_id` | `str` (property) | Runtime identifier of the active conversation session. |
| `get_state` | `get_state(key: str, default: Any = None) -> Any` | Thread-safe lookup returning the stored value or `default`. |
| `set_state` | `set_state(key: str, value: Any) -> None` | Thread-safe write storing `value` under `key` for the session lifetime. |
| `update_state` | `update_state(key: str, updater_fn: Callable[[Any], Any], default: Any = None) -> Any` | Atomically reads `key` (or `default`), applies `updater_fn` under the lock, stores the result, and returns it. Keep `updater_fn` fast and non-blocking. |
| `lock` | `lock() -> threading.RLock` | Returns the underlying reentrant lock for multi-key critical sections. |
| `with ctx:` | `__enter__() -> ToolContext` / `__exit__(...)` | Acquires and releases the reentrant lock as a context manager. |

## Notes

- `ToolContext` subclasses `StateStore` (`google.antigravity.utils.state.StateStore`). It works on `ToolWithSchema` callables, `Optional[ToolContext]`, and with `from __future__ import annotations`.
- Because synchronous tools run in worker threads and batched calls run concurrently, use `update_state()` or `with ctx:` for compound read-modify-write operations.
- State lives in memory for the active `Agent` session and is completely isolated from `HookContext`: values set in a tool are not visible in hooks, and vice versa.
- Source: https://antigravity.google/docs/sdk/tools (retrieved 2026-12-07)

## Related

- [custom-tools.md](./custom-tools.md)
- [hook-context.md](./hook-context.md)
