---
source: https://antigravity.google/docs/sdk/lifecycle
---

# HookContext (sharing state across hooks)

`HookRunner` passes a hierarchical `hooks.HookContext` (a thread-safe subclass of `google.antigravity.utils.state.StateStore`) to every hook invocation.

## Signature / Usage

```python
import time
from google.antigravity import hooks, types


@hooks.on_session_start
def init_session(context: hooks.HookContext) -> None:
    context.set_state("environment", "staging")


@hooks.pre_turn
def init_turn(_prompt: str) -> types.HookResult:
    # Registering a pre_turn hook creates a shared TurnContext across tool hooks
    return types.HookResult(allow=True)


@hooks.pre_tool_call_decide
def start_timer(
    ctx: hooks.HookContext, call: types.ToolCall
) -> types.HookResult:
    # Store start timestamp on the parent TurnContext keyed by tool call ID
    if ctx.parent is not None and call.id:
        ctx.parent.update_state(
            "timers",
            lambda d: {**d, call.id: time.monotonic()},
            default={},
        )
    return types.HookResult(allow=True)
```

## Options / Props

| Context | Parent | Created | Passed to |
| --- | --- | --- | --- |
| `SessionContext` | `None` (root) | Once per `HookRunner` | `on_session_start` and `on_session_end` |
| `TurnContext` | `session_context` | When a registered `pre_turn` hook runs | `pre_turn`, `post_turn`, and `stop` |
| `OperationContext` | `turn_context` | Per hook operation dispatch | Shared across the `pre_tool_call_decide` chain for a call; separate instances inheriting from `turn_context` for `post_tool_call`, `on_tool_error`, `on_interaction`, and `on_compaction` |

## Notes

- Register a `@hooks.pre_turn` hook whenever tool hooks need a shared `TurnContext` across `pre_tool_call_decide` and `post_tool_call`; without one, each tool hook dispatch receives an independent temporary `TurnContext`. Store per-call state on `context.parent` keyed by `call.id` / `result.id` when correlating the two.
- Every `HookContext` exposes `get_state(key, default=None)`, `set_state(key, value)`, `update_state(key, updater_fn, default=None)`, `lock()`, and `with context:`. Reads walk up `self.parent` when a key is missing locally, while `set_state()` and `update_state()` write to the local scope; access `context.parent` to mutate an ancestor scope intentionally.
- In decorated functions, name a parameter `context` or annotate it with the exact `hooks.HookContext` type (not a subclass such as `TurnContext` or a `| None` union; first or second parameter) to receive it automatically.
- `HookContext` is completely isolated from the `ToolContext` injected into custom Python tools; state is not shared in either direction.
- Source: https://antigravity.google/docs/sdk/lifecycle (retrieved 2026-12-07)

## Related

- [hooks.md](./hooks.md)
- [tool-context.md](./tool-context.md)
