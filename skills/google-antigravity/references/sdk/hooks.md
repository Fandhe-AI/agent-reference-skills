---
source: https://antigravity.google/docs/sdk/lifecycle
---

# Lifecycle hooks model and reference

Intercept turns, tool calls, errors, compactions, interactive prompts, and stop transitions with `google.antigravity.hooks`. Register through `LocalAgentConfig(hooks=[...])`.

## Signature / Usage

```python
@hooks.pre_tool_call_decide
def block_env_files(call: types.ToolCall) -> types.HookResult:
    raw_path = (
        call.canonical_path
        or call.args.get("AbsolutePath")
        or call.args.get("Path")
    )
    target = os.path.normpath(str(raw_path)) if raw_path else ""
    if os.path.basename(target) == ".env" or target.endswith(".env"):
        return types.HookResult(
            allow=False,
            message="Reading or modifying .env files is prohibited.",
        )
    return types.HookResult(allow=True)
```

```python
class SessionAuditHook(hooks.OnSessionStartHook, hooks.OnSessionEndHook):
    """Class-based hook registered for both session start and session end."""

    def __init__(self, label: str) -> None:
        self.label = label
        self.started = False

    async def run(self, context: hooks.HookContext, data: None) -> None:
        if not self.started:
            self.started = True
            print(f"[{self.label}] Session opened")
        else:
            print(f"[{self.label}] Session closed")
```

## Options / Props

### Hook base classes

| Class | Contract |
| --- | --- |
| `hooks.InspectHook[T]` | Read-only observability hook (`run(context, data) -> None`) for logging, metrics, and tracing. |
| `hooks.DecideHook[T]` | Blocking gate (`run(context, data) -> types.HookResult`) that allows or denies an action and, on `PreToolCallDecideHook`, can rewrite tool arguments using `modified_args`. |
| `hooks.TransformHook[T, R]` | Blocking handler (`run(context, data) -> R`) that shapes or produces a value, such as replacing a tool error message, answering an `ask_question` prompt, or continuing an idle turn. |

### The 10 lifecycle hooks

| Decorator | Class | Category | Input `data` | Return type | When it fires |
| --- | --- | --- | --- | --- | --- |
| `@hooks.on_session_start` | `OnSessionStartHook` | `InspectHook[None]` | `None` (omitted in decorator) | `None` | When the agent session opens. |
| `@hooks.on_session_end` | `OnSessionEndHook` | `InspectHook[None]` | `None` (omitted in decorator) | `None` | When the agent session closes. |
| `@hooks.pre_turn` | `PreTurnHook` | `DecideHook[types.Content]` | `types.Content` | `types.HookResult` | Before an SDK user turn begins. First `allow=False` blocks the turn (raising `AntigravityExecutionError` with `message` when draining `ChatResponse`). |
| `@hooks.post_turn` | `PostTurnHook` | `InspectHook[str]` | `str` | `None` | After a turn finishes, with the aggregated response text. |
| `@hooks.pre_tool_call_decide` | `PreToolCallDecideHook` | `DecideHook[types.ToolCall]` | `types.ToolCall` | `types.HookResult` | Before a built-in, custom, MCP, or subagent tool call executes (runs prior to declarative `policies`). Can allow, deny, or merge `modified_args`. |
| `@hooks.post_tool_call` | `PostToolCallHook` | `InspectHook[types.ToolResult]` | `types.ToolResult` | `None` | After a tool call succeeds, with its output (failed or cancelled calls dispatch `@hooks.on_tool_error` instead). |
| `@hooks.on_tool_error` | `OnToolErrorHook` | `TransformHook[Exception, Any]` | `ToolExecutionError` (`Exception`) | `str \| None` | When a built-in, custom, or MCP tool fails. A non-empty `str` replaces the error delivered to the model. |
| `@hooks.on_interaction` | `OnInteractionHook` | `TransformHook[AskQuestionInteractionSpec, QuestionHookResult]` | `types.AskQuestionInteractionSpec` | `types.QuestionHookResult` | When the agent invokes `ask_question` to prompt a human. |
| `@hooks.on_compaction` | `OnCompactionHook` | `InspectHook[types.Step]` | `types.Step` | `None` | When conversation history is compacted after exceeding the token threshold. |
| `@hooks.stop` | `StopHook` | `TransformHook[StopArgs, StopHookResult]` | `types.StopArgs` | `types.StopHookResult` | When the root trajectory reaches idle. Return `StopDecision.CONTINUE` with a `reason` to resume, or `ALLOW_STOP`. |

## Notes

- These are Antigravity SDK Python hooks, distinct from Claude Code hooks (anthropic-claude-code-extend skill), Codex hooks (openai-codex), and git hooks tools such as lefthook.
- Two authoring styles can be mixed in `LocalAgentConfig(hooks=[...])` (or `HookRunner(hooks=[...])` from `google.antigravity.hooks.hook_runner` at the session layer): function decorators `@hooks.<event>` wrapping sync `def` or `async def` functions (optionally declaring a `context` or `ctx: hooks.HookContext` parameter), and class subclasses `class MyHook(hooks.<Event>Hook)` implementing `async def run(self, context: hooks.HookContext, data: T) -> R`. One class may inherit multiple `*Hook` interfaces and `HookRunner` registers it in every matching pipeline.
- For static allow, deny, confirmation, workspace confinement, and automated safety assessment prefer declarative policies; use hooks for argument rewriting, custom error shaping, interactive UI bridging, continuation loops, or cross-step state and auditing.
- Samples: `hooks.py` (all 10 hooks) and `host_tool_hooks.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/lifecycle (retrieved 2026-12-07)

## Related

- [hook-patterns.md](./hook-patterns.md)
- [hook-context.md](./hook-context.md)
- [triggers.md](./triggers.md)
- [policy-builders.md](./policy-builders.md)
