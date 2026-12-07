---
source: https://antigravity.google/docs/sdk/lifecycle
---

# Common hook patterns

Gate and rewrite tool calls, transform tool failures, answer interactive questions, continue execution at idle, and audit turns and sessions.

## Signature / Usage

### Rewrite tool arguments

```python
@hooks.pre_tool_call_decide
async def clamp_search_limit(call: types.ToolCall) -> types.HookResult:
    if call.name == "search_logs" and call.args.get("limit", 0) > 50:
        # Shallow-merges into call.args; other keys (like "query") stay intact
        return types.HookResult(allow=True, modified_args={"limit": 50})
    return types.HookResult(allow=True)
```

### Transform tool failures

```python
@hooks.on_tool_error
async def guide_recovery(err: Exception) -> str | None:
    if isinstance(err, ToolExecutionError):
        source = (
            f"{err.server_name}/{err.tool_name}"
            if err.server_name
            else err.tool_name
        )
        if err.tool_name == "fetch_metrics":
            return (
                f"[{source} failed (call_id={err.call_id}): {err}] "
                "Do not retry fetch_metrics; report that live metrics are unavailable."
            )
    return None
```

### Handle interactive questions

```python
@hooks.on_interaction
async def answer_questions(
    spec: types.AskQuestionInteractionSpec,
) -> types.QuestionHookResult:
    responses: list[types.QuestionResponse] = []
    for entry in spec.questions:
        if entry.options:
            # Select the first option ID
            responses.append(
                types.QuestionResponse(
                    selected_option_ids=[entry.options[0].id]
                )
            )
        else:
            responses.append(
                types.QuestionResponse(freeform_response="Use PostgreSQL 16.")
            )
    return types.QuestionHookResult(responses=responses)
```

### Continue execution at idle

```python
@hooks.stop
async def require_verification(args: types.StopArgs) -> types.StopHookResult:
    if (
        args.continuation_count == 0
        and args.stop_reason == types.StopReason.UNSPECIFIED
        and not args.error_message
        and "Verification:" not in args.response_text
    ):
        return types.StopHookResult(
            decision=types.StopDecision.CONTINUE,
            reason="Add a concise 'Verification:' section listing the checks you ran.",
        )
    return types.StopHookResult(decision=types.StopDecision.ALLOW_STOP)
```

### Gate turns and audit

```python
@hooks.pre_turn
def reject_secret_prompts(prompt: types.Content) -> types.HookResult:
    if isinstance(prompt, str) and "BEGIN PRIVATE KEY" in prompt:
        return types.HookResult(
            allow=False,
            message="Remove private key material before sending prompts.",
        )
    return types.HookResult(allow=True)


@hooks.post_tool_call
def audit_tool(result: types.ToolResult) -> None:
    print(f"[tool] {result.name} (ok) id={result.id}")
```

## Notes

- `@hooks.pre_tool_call_decide` receives a `types.ToolCall` (`name`, `args`, `id`, `step_id`, `canonical_path`, `server_name`) and returns `types.HookResult(allow=True, message="", modified_args=None)`. `allow=False` blocks execution and reports `message` to the model; `allow=True, modified_args={...}` shallow-merges into `call.args`. Multiple hooks run in registration order before declarative `policies`; each (and any later policy rule) sees the cumulative merged `args`, the first `allow=False` short-circuits, and `allow=True` does not override a policy denial. Internal orchestration calls (`schedule`, `manage_task`, built-in skill lookup tools) bypass this hook. `call.canonical_path` normalizes common path keys (`path`, `file_path`, `directory_path`, `TargetFile`, `output_path`, `script_path`, `ScriptPath`); also check `call.args.get("AbsolutePath")` (used by built-in `view_file`).
- `@hooks.on_tool_error` runs for built-in, custom Python, and MCP tool failures. The runtime passes a `ToolExecutionError` (`from google.antigravity import ToolExecutionError`, a `RuntimeError` subclass) with `err.tool_name`, `err.server_name` (`None` for built-in and custom tools), `err.call_id`, and `err.step_id`. Return a non-empty `str` to replace the error shown to the model (short-circuiting later error hooks) or `None` to fall through; do not return `""`, which stops later error hooks while whitespace-only strings fall back to the default error text.
- `@hooks.on_interaction` bridges `ask_question` into a web UI, bot, or test harness. Input `types.AskQuestionInteractionSpec` has `questions: list[types.AskQuestionEntry]` (each `question: str`, `options: list[types.AskQuestionOption]` with `id: str` and `text: str`, `is_multi_select: bool` defaulting to `False` on local configs in `v0.1.24`). Return `types.QuestionHookResult(responses=[...], cancelled=False)` of `types.QuestionResponse(selected_option_ids=None, freeform_response="", skipped=False)`. On local configs in `v0.1.24`, `cancelled=True` is not forwarded separately; use `QuestionResponse(skipped=True)` (or `responses=[]`). Enable `BuiltinTools.ASK_QUESTION` explicitly with `AgentBehavior.INTERACTIVE`. For terminal prompts pass `AskQuestionHook()` from `google.antigravity.utils.interactive`.
- `@hooks.stop` fires when the root trajectory is about to become idle with `types.StopArgs` (`response_text`, `trajectory_id`, `continuation_count`, `stop_reason`, `error_message`). `StopDecision.CONTINUE` blocks termination, injects `reason` as a system prompt, and resumes the loop (`reason` must be non-empty and non-whitespace or Pydantic raises `ValueError`); `ALLOW_STOP` lets the turn end (default). Multiple stop hooks run sequentially and short-circuit on the first `CONTINUE`. Check `args.continuation_count` (0-based within the turn) and `args.stop_reason` so loops terminate.
- Combine `@hooks.pre_turn`, `@hooks.post_turn`, `@hooks.post_tool_call`, `@hooks.on_session_start`, `@hooks.on_session_end`, and `@hooks.on_compaction` (or a multi-interface hook class) for input validation and audit trails.
- Source: https://antigravity.google/docs/sdk/lifecycle (retrieved 2026-12-07)

## Related

- [hooks.md](./hooks.md)
- [hook-context.md](./hook-context.md)
- [human-in-the-loop.md](./human-in-the-loop.md)
