---
source: https://antigravity.google/docs/sdk/sessions
---

# Execution budgets (BudgetConfig) and StopReason

Pass `budget_config=types.BudgetConfig(...)` to cap model calls, tool executions, and token spend across the root conversation and any spawned subagents combined.

## Signature / Usage

```python
save_dir = "./agent_sessions"

# Initial session with a tight lifetime budget
initial_config = LocalAgentConfig(
    save_dir=save_dir,
    budget_config=types.BudgetConfig(
        max_model_calls=5,
        max_tool_calls=10,
        max_total_tokens=25_000,
    ),
)

async with Agent(initial_config) as agent:
    res = await agent.chat("Analyze failing unit tests in tests/.")
    print(await res.text())
    print(f"Stop reason: {res.stop_reason.value}")
    conv_id = agent.conversation_id

# Resume later with a fresh forward-looking budget for follow-up work
resumed_config = LocalAgentConfig(
    save_dir=save_dir,
    conversation_id=conv_id,
    session_continuation_mode=types.SessionContinuationMode.RESUME,
    budget_config=types.BudgetConfig(
        max_model_calls=3,
        max_output_tokens=4_000,
        scope=types.BudgetScope.FORWARD_LOOKING,
    ),
)
```

## Options / Props

### `BudgetConfig`

| Field | Type | Default | What it measures |
| --- | --- | --- | --- |
| `max_model_calls` | `int \| None` | `None` | Maximum model invocations (reasoning or generation calls) within `scope`. |
| `max_tool_calls` | `int \| None` | `None` | Maximum tool invocations across built-in, custom, and MCP tools within `scope`. |
| `max_input_tokens` | `int \| None` | `None` | Maximum net uncached input tokens (`prompt_token_count - cached_content_token_count`) accumulated across model calls within `scope`. |
| `max_output_tokens` | `int \| None` | `None` | Maximum cumulative output tokens (`candidates_token_count + thoughts_token_count`) within `scope`. |
| `max_total_tokens` | `int \| None` | `None` | Maximum cumulative total net tokens (net uncached input tokens plus output tokens) within `scope`. |
| `scope` | `types.BudgetScope` | `BudgetScope.LIFETIME` | Whether limits apply to cumulative spend from step 0 (`LIFETIME`) or only new spend after configuring or resuming (`FORWARD_LOOKING`). |

### `StopReason`

| `types.StopReason` member | Value | Meaning |
| --- | --- | --- |
| `StopReason.UNSPECIFIED` | `"UNSPECIFIED"` | Default value indicating normal turn completion without a budget or quota halt. |
| `StopReason.MAX_MODEL_CALLS_EXCEEDED` | `"MAX_MODEL_CALLS_EXCEEDED"` | Session reached or exceeded `BudgetConfig.max_model_calls`. |
| `StopReason.MAX_TOOL_CALLS_EXCEEDED` | `"MAX_TOOL_CALLS_EXCEEDED"` | Session reached or exceeded `BudgetConfig.max_tool_calls`. |
| `StopReason.MAX_INPUT_TOKENS_EXCEEDED` | `"MAX_INPUT_TOKENS_EXCEEDED"` | Net uncached input tokens reached or exceeded `BudgetConfig.max_input_tokens`. |
| `StopReason.MAX_OUTPUT_TOKENS_EXCEEDED` | `"MAX_OUTPUT_TOKENS_EXCEEDED"` | Cumulative output tokens (candidates plus thoughts) reached or exceeded `BudgetConfig.max_output_tokens`. |
| `StopReason.MAX_TOTAL_TOKENS_EXCEEDED` | `"MAX_TOTAL_TOKENS_EXCEEDED"` | Cumulative net tokens (uncached input plus output) reached or exceeded `BudgetConfig.max_total_tokens`. |
| `StopReason.QUOTA_EXHAUSTED` | `"QUOTA_EXHAUSTED"` | Backend model API quota was exhausted during the turn (raises `AntigravityExecutionError` on drain). |

## Notes

- All numeric limits default to `None` (unlimited) and must be `>= 1` when specified; any combination may be set. Limits are evaluated after each invocation; once cumulative usage reaches any limit, pending tool calls are denied and further model invocations halt with the corresponding `StopReason`.
- `BudgetScope.LIFETIME` (`"LIFETIME"`, default) counts everything from step 0, including prior sessions restored from `save_dir`. `BudgetScope.FORWARD_LOOKING` (`"FORWARD_LOOKING"`) measures only the delta consumed after the current session starts or resumes.
- Budget exhaustion (`MAX_*_EXCEEDED`) halts the turn cleanly instead of raising: drain the `ChatResponse` (for example `await response.text()`) and check `response.stop_reason`. `StopReason.QUOTA_EXHAUSTED` accompanies a terminal backend quota failure that raises `types.AntigravityExecutionError` on drain, with `response.stop_reason` still populated.
- Sample: `budget_limits.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/sessions (retrieved 2026-12-07)

## Related

- [session-persistence.md](https://antigravity.google/docs/sdk/sessions)
- [token-usage.md](https://antigravity.google/docs/sdk/observability)
- [error-handling.md](https://antigravity.google/docs/sdk/observability)
