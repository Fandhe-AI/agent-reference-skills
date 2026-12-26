---
source: https://antigravity.google/docs/sdk/sessions
---

# Conversation API and Step history

Every started `Agent` owns a Layer 2 `Conversation` at `agent.conversation` (accessing it before entering `async with Agent(config)` raises `RuntimeError`). Use it to inspect step history, per-trajectory token usage, compaction events, or low-level step streams.

## Signature / Usage

```python
from google.antigravity import Agent, LocalAgentConfig, types

async with Agent(LocalAgentConfig()) as agent:
    # Low-level send + step-by-step trajectory streaming
    await agent.conversation.send("List the main modules in this project.")
    async for step in agent.conversation.receive_steps():
        if (
            step.source == types.StepSource.MODEL
            and step.type == types.StepType.TEXT_RESPONSE
            and step.is_complete_response
        ):
            print(step.content)

    print(f"Turns: {agent.conversation.turn_count}")
    print(f"Recorded steps: {len(agent.conversation.history)}")
    print(f"Total tokens: {agent.conversation.total_usage.total_token_count}")
```

### Standalone `Conversation.create(strategy)`

```python
strategy = LocalConnectionStrategy(
    workspaces=["."],
    models=[
        ModelTarget(
            name=DEFAULT_MODEL,
            types=[ModelType.TEXT],
            endpoint=GeminiAPIEndpoint(),
        ),
    ],
    policies=policy.confirm_run_command(),
)

async with Conversation.create(strategy) as conversation:
    response = await conversation.chat("Summarize README.md.")
    print(await response.text())
    print(f"Session ID: {conversation.conversation_id}")
```

## Options / Props

### `Conversation` members

`Conversation(conn, *, max_history_size=10_000, history=None)` caps its in-memory `history` at 10,000 `Step` entries by default, trimming the oldest as newer arrive.

| Member | Signature / type | Description |
| --- | --- | --- |
| `Conversation.create` | `async with Conversation.create(strategy) as conv` | Classmethod async context manager that enters `strategy`, connects, and yields a `Conversation` seeded with any restored history. |
| `chat(prompt=None, **kwargs)` | `async -> types.ChatResponse` | Calls `send(prompt, **kwargs)` and returns a lazy streaming `ChatResponse`. |
| `send(prompt, **kwargs)` | `async -> None` | Sends a `Content` prompt. If a previous turn is still active, drains remaining steps into history (or awaits `wait_for_idle()`) first. |
| `receive_steps()` | `AsyncIterator[types.Step]` | Yields `Step` objects as they arrive, appends each to `history`, and exits once the turn is idle (concurrent calls raise `RuntimeError`). |
| `receive_chunks()` | `AsyncIterator[StreamChunk \| ToolCall]` | Wraps `receive_steps()` and yields real-time `types.Thought`, `types.Text`, and deduplicated `types.ToolCall` events. |
| `get_last_structured_output()` | `-> Any \| None` | Parsed structured output from the most recent root `FINISH` step, or `None`. |
| `history` | `list[types.Step]` | Shallow copy of accumulated steps in arrival order (up to `max_history_size`, default `10_000`). |
| `clear_history()` | `-> None` | Clears recorded steps, turn indices, compaction indices, and cached turn output without closing the session. |
| `compaction_indices` | `list[int]` | Positions in `history` of completed `COMPACTION` steps with `depth == 0` (when subagents are active on local sessions, also check `not step.parent_trajectory_id` to restrict to root compactions). |
| `turn_count` | `int` | Number of `send()` calls recorded in the current history window. |
| `last_response` | `str` | `content` of the most recent step with `is_complete_response=True`, or `""`. |
| `last_turn_usage` | `UsageMetadata \| None` | Token usage delta for the most recent turn, or `None` if zero or unavailable. |
| `total_usage` | `UsageMetadata` | Cumulative token usage across all turns. |
| `trajectory_usages` | `dict[str, UsageMetadata]` | Cumulative token usage keyed by `trajectory_id`. |
| `conversation_id` | `str` | Active conversation identifier (`""` on local sessions, and `None` on `agent.conversation_id`, until the first live step of a turn is received). |
| `sandbox_status` | `SandboxStatus \| None` | OS command sandbox availability reported at handshake. |
| `connection` | `Connection` | Underlying Layer 3 transport. |
| `is_idle` | `bool` | `True` when no turn is executing. |
| `wait_for_idle()` | `async -> None` | Blocks until the active turn completes. |
| `wait_for_wakeup(timeout=300.0)` | `async -> bool` | Delegates to `Connection.wait_for_wakeup(timeout)`. Blocks up to `timeout` seconds on custom `Connection` implementations that support background wakeups (`True` on wakeup, `False` on timeout); returns `False` immediately without blocking on local connections (`LocalAgentConfig`, `LiteRTAgentConfig`, and `LocalOpenAIAgentConfig`). |
| `cancel()` | `async -> None` | Cancels the turn currently in progress. |
| `disconnect()` | `async -> None` | Closes the underlying connection transport. |

### `Step` fields

| Field | Type | Description |
| --- | --- | --- |
| `id` | `str` | Step identifier (`""` when unset). |
| `step_index` | `int` | Zero-based index of the step within its trajectory. |
| `trajectory_id` | `str` | Trajectory that emitted the step (matches `conversation_id` or `"main"` for the root agent; unique per subagent). |
| `parent_trajectory_id` | `str` | Parent trajectory identifier for subagent steps (`""` for root steps). |
| `depth` | `int` | Nesting depth (defaults to `0`; local harness steps do not populate `depth` for subagents, so check `bool(step.parent_trajectory_id)`). |
| `type` | `types.StepType` | `TEXT_RESPONSE`, `TOOL_CALL`, `SYSTEM_MESSAGE`, `COMPACTION`, `FINISH`, `THINKING`, or `UNKNOWN`. |
| `source` | `types.StepSource` | `SYSTEM`, `USER`, `MODEL`, or `UNKNOWN`. |
| `target` | `types.StepTarget` | `USER` (`"TARGET_USER"`), `ENVIRONMENT` (`"TARGET_ENVIRONMENT"`), `UNSPECIFIED` (`"TARGET_UNSPECIFIED"`), or `UNKNOWN`. |
| `status` | `types.StepStatus` | `ACTIVE`, `DONE`, `WAITING_FOR_USER`, `ERROR`, `CANCELED`, or `UNKNOWN`. |
| `content` / `content_delta` | `str` | Full text content or incremental text delta. |
| `thinking` / `thinking_delta` | `str` | Full reasoning text or incremental reasoning delta. |
| `tool_calls` | `list[types.ToolCall]` | Tool invocations associated with the step. |
| `error` | `str` | Error message when `status` is `StepStatus.ERROR`. |
| `is_complete_response` | `bool \| None` | `True` when the step carries a finalized response message. |
| `structured_output` | `Any \| None` | Parsed JSON payload extracted on `StepType.FINISH` steps when `response_schema` is configured. |
| `workflow_progress` | `beta.WorkflowProgress \| None` | Progress metadata for `run_workflow` steps. |

## Notes

- `Conversation.create(strategy)` manages the strategy lifecycle and records history, usage, and compaction indices, while `LocalAgentConfig` and `Agent` add default model and safety-policy wiring, declarative policy validation, bulk hook registration, MCP server bridging, `ToolContext` injection, and `TriggerRunner` startup. Prefer `agent.conversation` unless you manage a `ConnectionStrategy` directly.
- `Step.usage_metadata` is deprecated because token usage is reported per model invocation. Use `response.usage_metadata`, `conversation.last_turn_usage`, `conversation.total_usage`, or `conversation.trajectory_usages`.
- Source: https://antigravity.google/docs/sdk/sessions (retrieved 2026-12-26)

## Related

- [session-persistence.md](./session-persistence.md)
- [token-usage.md](./token-usage.md)
- [reference-responses-conversation.md](./reference-responses-conversation.md)
