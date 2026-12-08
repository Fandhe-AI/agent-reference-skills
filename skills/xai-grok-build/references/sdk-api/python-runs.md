---
source: https://docs.grok.com/build/agents-window/sdk/python
---

# Python SDK: Runs, Streaming and Stream Events

Each `agent.send()` returns a `Run` (`AsyncRun` for async agents). The agent retains conversation context across runs; the run is the unit of work for one prompt.

## Signature / Usage

```python
print(agent.send("Find the bug in src/auth.py").text())

# Same agent, full conversation context is preserved.
print(agent.send("Fix it and add a regression test").text())
```

```python
run = agent.send(
    {
        "text": "What's in this screenshot?",
        "images": [{"data": base64_png, "mime_type": "image/png"}],
    }
)
```

```python
from cursor_sdk import SDKImage, UserMessage

run = agent.send(
    UserMessage(
        text="What's in this screenshot?",
        images=[SDKImage.from_file("screenshot.png")],
    )
)
```

### Run

```python
class Run:
    id: str
    agent_id: str
    status: str  # "running" | "finished" | "error" | "cancelled" | "expired"
    result: str
    model: ModelSelection | None
    duration_ms: int
    git: RunGitInfo | None
    created_at: str | None
    usage: TokenUsage | None  # cumulative; property on the live handle

    def stream(self) -> Iterator[SDKMessage]: ...
    def messages(self) -> Iterator[SDKMessage]: ...
    def events(self) -> Iterator[RunStreamEvent]: ...
    def iter_text(self) -> Iterator[str]: ...
    def text(self) -> str: ...
    def wait(self) -> RunResult: ...
    def cancel(self) -> None: ...
    def conversation(self) -> list[ConversationTurn]: ...
    def conversation_json(self) -> str: ...
    def observe(self, *, after_offset: str | None = None) -> Iterator[RunStreamEvent]: ...

    def supports(self, operation: str) -> bool: ...
    def unsupported_reason(self, operation: str) -> str | None: ...
    def on_did_change_status(
        self, listener: Callable[[str], None]
    ) -> Callable[[], None]: ...
```

### Streaming

```python
run = agent.send("Find the bug in src/auth.py")

for message in run.messages():
    if message.type == "assistant":
        for block in message.message.content:
            if block.type == "text":
                print(block.text, end="")
    elif message.type == "thinking":
        print(message.text, end="")
    elif message.type == "tool_call":
        print(f"[tool] {message.name}: {message.status}")
    elif message.type == "status":
        print(f"[status] {message.status}")
    elif message.type == "usage":
        print(f"[usage] turn total={message.usage.total_tokens}")
```

### Waiting without streaming

```python
result = run.wait()

print(result.status)       # "finished" | "error" | "cancelled" | "expired"
print(result.result)       # final assistant text, if any
print(result.model)        # resolved ModelSelection used for this run
print(result.duration_ms)
print(result.usage)        # cumulative TokenUsage, or None if unavailable
print(result.git)          # RunGitInfo on cloud
```

```python
result = await run.wait()
```

### Token usage

```python
@dataclass(frozen=True)
class TokenUsage:
    input_tokens: int
    output_tokens: int
    cache_read_tokens: int
    cache_write_tokens: int
    total_tokens: int
    reasoning_tokens: int | None = None
```

```python
result = run.wait()

if result.usage is not None:
    print(f"total: {result.usage.total_tokens}")
    print(f"in: {result.usage.input_tokens}, out: {result.usage.output_tokens}")
    print(
        f"cache read/write: {result.usage.cache_read_tokens}/{result.usage.cache_write_tokens}"
    )
else:
    print("no usage reported for this run")
```

```python
for message in run.messages():
    if message.type == "usage":
        print(f"turn used {message.usage.total_tokens} tokens")

# Or after wait / without consuming messages yourself:
result = run.wait()
print(run.usage, result.usage)
```

### Reading text output

```python
for chunk in run.iter_text():
    print(chunk, end="")

final_text = run.text()
```

### Cancelling a run

```python
run.cancel()
```

```python
if run.status == "running":
    run.cancel()
```

### Reading run state

```python
print(run.id)
print(run.status)  # "running" | "finished" | "error" | "cancelled" | "expired"

stop = run.on_did_change_status(lambda status: print(f"status changed to {status}"))
stop()  # remove the listener

turns = run.conversation()
```

### Per-run model override

```python
from cursor_sdk import ModelParameterValue, ModelSelection, SendOptions

run = agent.send(
    "Plan the refactor",
    SendOptions(
        model=ModelSelection(
            id="composer-2.5",
            params=[ModelParameterValue(id="fast", value="true")],
        ),
    ),
)
```

### Per-run environment variables

```python
from cursor_sdk import CloudSendOptions, SendOptions

run = agent.send(
    "Deploy the preview environment",
    SendOptions(
        cloud=CloudSendOptions(env_vars={"DEPLOY_TOKEN": mint_short_lived_token()}),
    ),
)
```

### Conversation mode

```python
from cursor_sdk import Agent, AgentOptions, CloudAgentOptions, CloudRepository, SendOptions

with Agent.create(
    AgentOptions(
        model="composer-2.5",
        mode="plan",
        cloud=CloudAgentOptions(
            repos=[CloudRepository(url="https://github.com/your-org/your-repo")],
        ),
    )
) as agent:
    agent.send("Design the auth refactor").wait()
    agent.send(
        "Looks good, start building",
        SendOptions(mode="agent"),
    ).wait()
```

### Streaming raw deltas

```python
from cursor_sdk import SendOptions

def on_delta(update):
    if update.type in ("text-delta", "thinking-delta"):
        print(update.text, end="")

run = agent.send(
    "Refactor the utils module",
    SendOptions(on_delta=on_delta, on_step=lambda step: print(f"[step] {step.type}")),
)
run.wait()
```

```python
from cursor_sdk.events import TextDeltaUpdate, ToolCallStartedUpdate

if isinstance(update, TextDeltaUpdate):
    print(update.text)
```

### Stream events

```python
SDKMessage = (
    SDKSystemMessage
    | SDKUserMessageEvent
    | SDKAssistantMessage
    | SDKThinkingMessage
    | SDKToolUseMessage
    | SDKStatusMessage
    | SDKTaskMessage
    | SDKRequestMessage
    | SDKSummaryMessage
    | SDKUsageMessage
    | Mapping[str, Any]
)
```

```python
@dataclass(frozen=True)
class SDKUsageMessage:
    type: Literal["usage"]
    agent_id: str
    run_id: str
    usage: TokenUsage
```

```python
for event in run.events():
    print(event.kind, event.offset)
```

### Interaction updates

```python
InteractionUpdate = (
    TextDeltaUpdate
    | ThinkingDeltaUpdate
    | ThinkingCompletedUpdate
    | ToolCallStartedUpdate
    | ToolCallCompletedUpdate
    | PartialToolCallUpdate
    | TokenDeltaUpdate
    | StepStartedUpdate
    | StepCompletedUpdate
    | TurnEndedUpdate
    | UserMessageAppendedUpdate
    | SummaryUpdate
    | SummaryStartedUpdate
    | SummaryCompletedUpdate
    | ShellOutputDeltaUpdate
    | UnknownInteractionUpdate
    | Mapping[str, Any]
)
```

### Conversation types

```python
@dataclass(frozen=True)
class ConversationTurn:
    type: str  # "agentConversationTurn" | "shellConversationTurn"
    turn: AgentConversationTurn | ShellConversationTurn | Mapping[str, Any]

@dataclass(frozen=True)
class AgentConversationTurn:
    user_message: Mapping[str, Any] | None = None
    steps: Sequence[ConversationStep] = ()

@dataclass(frozen=True)
class ShellConversationTurn:
    shell_command: ShellCommand | None = None
    shell_output: ShellOutput | None = None

ConversationStep = (
    AssistantConversationStep
    | ToolCallConversationStep
    | ThinkingConversationStep
    | Mapping[str, Any]
)
```

```python
for turn in run.conversation():
    if turn.type == "agentConversationTurn":
        for step in turn.turn.steps:
            print(step.type)
    elif turn.type == "shellConversationTurn":
        print(turn.turn.shell_command, turn.turn.shell_output)
```

## Options / Props

### SendOptions

| Property | Type | Description |
| :--- | :--- | :--- |
| `model` | `str \| ModelSelection \| Mapping[str, Any]` | Per-send model override. If omitted, uses `agent.model`. Sticky after a successful send. |
| `mode` | `"agent" \| "plan"` | Per-send conversation mode override. If omitted on follow-ups, keeps the conversation's current mode. |
| `mcp_servers` | `Mapping[str, McpServerConfig]` | Inline MCP server definitions. Fully replaces creation-time servers for this run. |
| `cloud.env_vars` | `Mapping[str, str]` | Cloud agents only. Per-run environment variables injected for this run and removed when it finishes. Overrides agent-scoped `env_vars` by name for this run only. |
| `local.force` | `bool` | Local agents only. Defaults to `None` (unset). Set `True` to expire a stuck active run before starting this message. Cloud returns `409 agent_busy` server-side, so no equivalent is needed. |
| `idempotency_key` | `str` | Optional client-generated idempotency key for the send. |
| `on_step` | `Callable[[ConversationStep], Any]` | Callback after each completed conversation step (text, thinking, or tool batch). |
| `on_delta` | `Callable[[InteractionUpdate], Any]` | Callback per raw `InteractionUpdate`. |

### TokenUsage fields

| Field | Description |
| :--- | :--- |
| `input_tokens` | Prompt tokens sent to the model. |
| `output_tokens` | Tokens generated by the model. |
| `cache_read_tokens` | Tokens served from the prompt cache. |
| `cache_write_tokens` | Tokens written to the prompt cache. |
| `total_tokens` | `input_tokens + output_tokens`. Cache reads and writes are already part of `input_tokens`. Excludes `reasoning_tokens`. |
| `reasoning_tokens` | Reasoning tokens, a subset of `output_tokens`. `None` when the model or runtime didn't report it. |

### Message types

| `type` | Dataclass | Key fields |
| :--- | :--- | :--- |
| `"system"` | `SDKSystemMessage` | `subtype`, `model`, `tools` |
| `"user"` | `SDKUserMessageEvent` | `message.content` |
| `"assistant"` | `SDKAssistantMessage` | `message.content` with `TextBlock` and `ToolUseBlock` values |
| `"thinking"` | `SDKThinkingMessage` | `text`, `thinking_duration_ms` |
| `"tool_call"` | `SDKToolUseMessage` | `call_id`, `name`, `status`, `args`, `result`, `truncated` |
| `"status"` | `SDKStatusMessage` | `status`, `message` |
| `"task"` | `SDKTaskMessage` | `status`, `text` |
| `"request"` | `SDKRequestMessage` | `request_id` |
| `"summary"` | `SDKSummaryMessage` | `status`, `fallback` |
| `"usage"` | `SDKUsageMessage` | `usage` (`TokenUsage`) |

## Notes

- `SDKImage.data_image(base64_data, mime_type)` and `SDKImage.url_image(url)` are also available; `SDKImage.from_file(path)` reads from disk and base64-encodes.
- `run.stream()` is an alias for `run.messages()`. Iterating `run` directly yields `RunStreamEvent` envelopes, the same as `run.events()`. `AsyncRun` exposes the same state fields; methods that do I/O are async (`async for message in run.stream()`, `await run.text()`, `await run.wait()`, `await run.cancel()`, `await run.conversation()`, `async for event in run.observe()`).
- A run stream is consumable once. `run.messages()`, `run.events()`, and `run.iter_text()` all draw from the same stream. After completion the run holds the terminal result (`run.result`, `run.status`, `run.usage`, `run.git`); `run.wait()` drains remaining events and returns the typed `RunResult`.
- `iter_text()` yields assistant text as it streams; `text()` returns the final terminal text, blocking on `wait()` if the run is still running.
- `run.cancel()` moves status to `"cancelled"`, stops the stream and in-flight tool calls; partial output stays on the `Run`. Cancelling a run that is already terminal (`"finished"`, `"error"`, `"cancelled"`, `"expired"`) raises `UnsupportedRunOperationError`.
- `run.usage` / `result.usage` are cumulative and `None` when no turn reported usage (cancelled run, runtime without usage, detached cloud snapshot not yet reconciled). Per-turn numbers arrive as the `usage` stream event. `to_token_usage` / `sum_token_usage` are exported for advanced callers. Wire JSON is camelCase; Python dataclasses use snake_case. `run.usage` is a sync property on `AsyncRun`. Token counts say nothing about cost; use `agent.get_usage()`.
- `run.conversation()` returns typed `list[ConversationTurn]`; `run.conversation_json()` returns the raw JSON string. `on_step` callbacks fire per `ConversationStep`, not per turn; tool-call step payloads are untyped `Mapping[str, Any]`.
- Per-run `cloud.env_vars` are removed from the VM when the run finishes, win over agent-scoped values for that run only, work on the first send, can't start with `CURSOR_`, and are cloud-only and unavailable for agents against public repositories. For local agents set variables on the process before `send()`.
- `on_delta` / `on_step`: sync callbacks are called inline; async callbacks may be sync or async and awaitable return values are awaited before the next event. Concrete update subclasses live in `cursor_sdk.events` (still importable from `cursor_sdk` for backward compatibility; new code should use `cursor_sdk.events`).
- `SDKSummaryMessage` is emitted when the agent summarizes its conversation near the context limit; `status` is `"running"` then `"completed"` or `"error"`; `fallback=True` on a completed message means the model couldn't write the summary and a trimmed copy of the transcript was saved. `SummaryCompletedUpdate` carries `failed` and `fallback`.
- Tool call schema is not stable: treat `args` and `result` as untyped data; the envelope (`type`, `call_id`, `name`, `status`) is stable. `SDKToolUseMessage` is emitted twice for most tool calls (running with `args`, then completed/error with `result`). `PartialToolCallUpdate` carries streaming args before the call commits.
- `run.events()` yields lower-level `RunStreamEvent` envelopes with offsets, terminal result envelopes, and raw interaction updates.
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-07)

## Related

- [Python SDK](./python-sdk.md)
- [Python SDK: managing agents](./python-agent-management.md)
- [Python SDK: errors](./python-errors.md)
- TypeScript SDK: runs (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
