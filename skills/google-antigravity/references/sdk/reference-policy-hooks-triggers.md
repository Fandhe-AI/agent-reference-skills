---
source: https://antigravity.google/docs/sdk/reference
---

# API reference: policies, hooks, and triggers

Symbols of `google.antigravity.policy`, `google.antigravity.hooks`, and `google.antigravity.triggers`.

## Signature / Usage

```python
enforce(policies, *, mcp_servers=None) -> PreToolCallDecideHook
```

```python
every(interval_seconds: float, callback) -> Trigger
```

## Options / Props

### Policies (`google.antigravity.policy`)

| Group | Symbols |
| --- | --- |
| Types | `Decision` (`APPROVE`, `DENY`, `ASK_USER`), `Policy(tool, decision, when=None, ask_user=None, name="", reason="")`, `AutoPolicy(ask_user=None, name="auto", model=None)` |
| Builders | `allow(tool, mcp_tools=None, *, when=None, name="")`, `deny(tool, mcp_tools=None, *, when=None, name="", reason="")`, `ask_user(tool, mcp_tools=None, *, handler=None, when=None, name="", reason="")` |
| Presets | `confirm_run_command(handler=None)`, `safe_defaults(handler)`, `workspace_only(workspaces)`, `allow_all()`, `deny_all()`, `auto(*, name="auto", handler=None, model=None)` |
| `google.antigravity.hooks.policy` | `enforce(policies, *, mcp_servers=None) -> PreToolCallDecideHook`, `flatten_policies(policies) -> list[Policy]`, `Predicate`, `AskUserHandler` |

### Hooks (`google.antigravity.hooks`)

Decorators accept sync or async callables and inject `HookContext` when a parameter is named `context` or typed as `HookContext`. Base classes: `InspectHook[T]`, `DecideHook[T]`, `TransformHook[T, R]`. Context hierarchy (inherits `StateStore`): `HookContext` (`SessionContext` -> `TurnContext` -> `OperationContext` in `google.antigravity.hooks.hooks`). Runner: `HookRunner(hooks=None, ...)` in `google.antigravity.hooks.hook_runner`.

| Decorator | Class | Category | Input `data` | Return |
| --- | --- | --- | --- | --- |
| `@on_session_start` | `OnSessionStartHook` | `InspectHook` | None (`None` on `.run()`) | `None` |
| `@on_session_end` | `OnSessionEndHook` | `InspectHook` | None (`None` on `.run()`) | `None` |
| `@pre_turn` | `PreTurnHook` | `DecideHook` | `Content` | `HookResult` |
| `@post_turn` | `PostTurnHook` | `InspectHook` | `str` | `None` |
| `@pre_tool_call_decide` | `PreToolCallDecideHook` | `DecideHook` | `ToolCall` | `HookResult` (optional `modified_args`) |
| `@post_tool_call` | `PostToolCallHook` | `InspectHook` | `ToolResult` | `None` |
| `@on_tool_error` | `OnToolErrorHook` | `TransformHook` | `Exception` (`ToolExecutionError`) | `str \| None` |
| `@on_interaction` | `OnInteractionHook` | `TransformHook` | `AskQuestionInteractionSpec` | `QuestionHookResult` |
| `@on_compaction` | `OnCompactionHook` | `InspectHook` | `Step` | `None` |
| `@stop` | `StopHook` | `TransformHook` | `StopArgs` | `StopHookResult` |

### Triggers (`google.antigravity.triggers`)

| Symbol | Signature / Fields | Description |
| --- | --- | --- |
| `@trigger` | `trigger(func: Callable[[TriggerContext], Awaitable[None]])` | Validates a single-argument `async def` trigger and marks `__is_trigger__ = True`. |
| `Trigger` | `Callable[[TriggerContext], Awaitable[None]]` | Trigger callable type alias. |
| `TriggerContext` | `async send(content: str) -> None` | Per-trigger handle that pushes notifications into the active agent connection. |
| `every` | `every(interval_seconds: float, callback) -> Trigger` | Invokes `await callback(ctx)` repeatedly after each `interval_seconds` (`> 0`). |
| `on_file_change` | `on_file_change(path: str \| Path, callback) -> Trigger` | Watches `path` and invokes `await callback(ctx, changes: Sequence[FileChange])`. Lazily imports `watchfiles` (install separately). |
| `FileChange` / `FileChangeKind` | `FileChange(kind: FileChangeKind, path: str)`; `ADDED = "added"`, `MODIFIED = "modified"`, `DELETED = "deleted"` | Frozen change record emitted by `on_file_change`. |
| `TriggerRunner` | `TriggerRunner(triggers, connection)` (`start()`, `stop()`, `is_running`, `async with`) | Imported from `google.antigravity.triggers.trigger_runner` for Layer 2 sessions. |

## Notes

- Source: https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [policy-builders.md](./policy-builders.md)
- [hooks.md](./hooks.md)
- [triggers.md](./triggers.md)
