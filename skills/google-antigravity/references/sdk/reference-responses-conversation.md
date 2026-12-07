---
source: https://antigravity.google/docs/sdk/reference
---

# API reference: ChatResponse, Conversation, and Step

`ChatResponse` iterators each return an independent cursor over a shared buffer (safe to consume sequentially or concurrently with `asyncio.gather`). `Conversation` is available through `agent.conversation` or standalone.

## Signature / Usage

```python
async with Conversation.create(strategy) as conversation:
```

```python
async for token in response: ...
```

## Options / Props

### `ChatResponse` (`google.antigravity.types`)

| Member | Signature or type | Description |
| --- | --- | --- |
| `__aiter__` | `async for token in response: ...` (`AsyncIterator[str]`) | Streams conversational `Text.text` deltas. |
| `thoughts` | `AsyncIterator[str]` | Streams internal model reasoning `Thought.text` deltas. |
| `tool_calls` | `AsyncIterator[ToolCall]` | Streams deduplicated `ToolCall` dispatches in real time. |
| `chunks` | `AsyncIterator[StreamChunk \| ToolCall \| ToolResult]` | Unfiltered stream of items (`Agent.chat()` and `Conversation.chat()` emit `Text`, `Thought`, and `ToolCall` items; inspect `ToolResult` using `@hooks.post_tool_call`). |
| `text()` | `async text() -> str` | Drains the stream and returns concatenated response text. |
| `resolve()` | `async resolve() -> list[StreamChunk \| ToolCall \| ToolResult]` | Drains the stream and returns all buffered items. |
| `structured_output()` | `async structured_output() -> Any \| None` | Drains the stream (re-raising any stream error) and returns the parsed root-turn `response_schema` payload, or `None`. |
| `cancel()` | `async cancel() -> None` | Aborts the active turn on the backend (no-op if already finished), raising `AntigravityCancelledError` to consumers. |
| `usage_metadata` | `UsageMetadata \| None` | Per-turn accumulated token usage (snapshotted on completion). |
| `stop_reason` | `StopReason` | Per-turn stop reason (snapshotted on completion). |

### Chunk and telemetry models

| Model | Fields |
| --- | --- |
| `StreamChunk` | `step_index: int` (frozen base) |
| `Text` | `step_index: int`, `text: str` |
| `Thought` | `step_index: int`, `text: str`, `signature: bytes \| None = None` |
| `ToolCall` | `name: BuiltinTools \| str`, `args: dict[str, Any] = {}`, `id: str \| None = None`, `step_id: str \| None = None`, `canonical_path: str \| None = None`, `server_name: str \| None = None` |
| `ToolResult` | `name: BuiltinTools \| str`, `id: str \| None = None`, `step_id: str \| None = None`, `result: Any = None`, `error: str \| None = None`, `exception: Exception \| None = None`, `server_name: str \| None = None` |
| `UsageMetadata` | `prompt_token_count=None`, `cached_content_token_count=None`, `candidates_token_count=None`, `thoughts_token_count=None`, `total_token_count=None`, `service_tier=None`; supports `+`, `-`, scalar `*`, and `sum()` |
| `SandboxStatus` | `available: bool`, `unavailable_reason: str \| None = None` |

### `Conversation` (`google.antigravity.conversation.conversation`)

Constructor `Conversation(conn, *, max_history_size=10_000, history=None)`.

| Member | Signature or type | Description |
| --- | --- | --- |
| `create` | `async with Conversation.create(strategy) as conv:` | Context manager that enters a `ConnectionStrategy` and yields a `Conversation` seeded with any restored history. |
| `chat` | `async chat(prompt: Content \| None = None, **kwargs) -> ChatResponse` | Sends `prompt` (draining any unconsumed prior turn first) and returns a `ChatResponse`. |
| `send` | `async send(prompt: Content \| None, **kwargs) -> None` | Low-level non-blocking prompt send. |
| `receive_steps` | `receive_steps() -> AsyncIterator[Step]` | Yields and records `Step` updates until the turn becomes idle. |
| `receive_chunks` | `receive_chunks() -> AsyncIterator[StreamChunk \| ToolCall]` | Yields semantic `Thought`, `Text`, and deduplicated `ToolCall` chunks for the active turn. |
| `get_last_structured_output` | `get_last_structured_output() -> Any \| None` | Returns the parsed structured output from the most recent root `FINISH` step, or `None`. |
| `clear_history` | `clear_history() -> None` | Clears in-memory step history, turn indices, and compaction indices without closing the session. |
| `history` | `list[Step]` | Copy of recorded steps across all turns (up to `max_history_size`; `0` disables trimming). |
| `last_response` | `str` | Content of the most recent step with `is_complete_response=True`, or `""`. |
| `turn_count` | `int` | Number of `send()` calls recorded in history. |
| `compaction_indices` | `list[int]` | Indices in `history` of completed (`StepStatus.DONE`) `StepType.COMPACTION` steps with `depth == 0` (on local configs, also check `not step.parent_trajectory_id` to exclude subagent compactions). |
| `total_usage` / `last_turn_usage` / `trajectory_usages` | `UsageMetadata` / `UsageMetadata \| None` / `dict[str, UsageMetadata]` | Cumulative session usage, last-turn delta, and per-trajectory cumulative usage map. |
| `conversation_id` / `sandbox_status` / `is_idle` / `connection` | `str` / `SandboxStatus \| None` / `bool` / `Connection` | Session ID, OS sandbox status, idle state, and underlying Layer 3 `Connection`. |
| `cancel` / `wait_for_idle` / `wait_for_wakeup` / `disconnect` | `async cancel()`, `async wait_for_idle()`, `async wait_for_wakeup(timeout=300.0) -> bool`, `async disconnect()` | Turn cancellation, idle/wakeup synchronization, and transport shutdown. |

### `Step` and step enums

| Item | Definition |
| --- | --- |
| `Step` fields | `id: str = ""`, `step_index: int = 0`, `trajectory_id: str = ""`, `parent_trajectory_id: str = ""` (non-empty for subagent steps), `depth: int = 0` (remains `0` for subagent steps on local agent configs; filter subagent steps using `parent_trajectory_id`), `type: StepType = UNKNOWN`, `source: StepSource = UNKNOWN`, `target: StepTarget = UNKNOWN`, `status: StepStatus = UNKNOWN`, `content: str = ""`, `content_delta: str = ""`, `thinking: str = ""`, `thinking_delta: str = ""`, `tool_calls: list[ToolCall] = []`, `error: str = ""`, `is_complete_response: bool \| None = None`, `structured_output: Any \| None = None`, `workflow_progress: WorkflowProgress \| None = None`, `usage_metadata: UsageMetadata \| None = None` (deprecated). `LocalConnectionStep` in `connections.local` extends `Step` with `http_code: int = 0`. |
| `StepType` | `TEXT_RESPONSE`, `TOOL_CALL`, `SYSTEM_MESSAGE`, `COMPACTION`, `FINISH`, `THINKING`, `UNKNOWN` |
| `StepSource` | `SYSTEM`, `USER`, `MODEL`, `UNKNOWN` |
| `StepTarget` | `USER` (`"TARGET_USER"`), `ENVIRONMENT` (`"TARGET_ENVIRONMENT"`), `UNSPECIFIED` (`"TARGET_UNSPECIFIED"`), `UNKNOWN` (`"UNKNOWN"`) |
| `StepStatus` | `ACTIVE`, `DONE`, `WAITING_FOR_USER`, `ERROR`, `CANCELED`, `UNKNOWN` |

## Notes

- Source: https://antigravity.google/docs/sdk/reference (retrieved 2026-12-07)

## Related

- [chat-response.md](./chat-response.md)
- [conversation.md](./conversation.md)
- [reference-types.md](./reference-types.md)
