# Python plugin SDK: Hook events and results (2/2)

Every event except `ModelOutput` also has `present` and `empty_ids`. See `Event`.

## Signature / Usage

### InvalidResult

`from hermes_sdk.hooks import InvalidResult`

```python
class InvalidResult(TypeError): ...
```

### Job

`from hermes_sdk.hooks import Job`

```python
Job(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
)
```

### Json

`from hermes_sdk.hooks import Json`

```python
Json: TypeAlias = bool | int | float | str | None | list['Json'] | dict[str, 'Json']
```

### LoopStopped

`from hermes_sdk.hooks import LoopStopped`

```python
LoopStopped(
    *,
    session_key: SessionKey,
    platform: str,
    reason: str,
    invalidation_reason: str,
)
```

### MemberId

`from hermes_sdk.hooks import MemberId`

```python
MemberId = NewType('MemberId', str)
```

### ModifyArgs

`from hermes_sdk.hooks import ModifyArgs`

```python
ModifyArgs(patch: Mapping[str, InputJson])
```

### Notice

`from hermes_sdk.hooks import Notice`

```python
Notice(text: str)
```

### OutputHook

`from hermes_sdk.hooks import OutputHook`

```python
OutputHook(
    name: str,
    event: type[_E_co],
    actions: tuple[type, ...] = (),
    phase: Literal['observe', 'transform', 'edit', 'decide'] = 'observe',
)
```

### PlatformEvent

`from hermes_sdk.hooks import PlatformEvent`

```python
PlatformEvent(
    *,
    platform: str,
    event_type: str,
    payload_view: Arguments,
)
```

### PluginId

`from hermes_sdk.hooks import PluginId`

```python
PluginId = NewType('PluginId', str)
```

### Prompt

`from hermes_sdk.hooks import Prompt`

```python
Prompt(
    *,
    session_id: SessionId,
    kind: str,
    prompt_id: str | int,
    execution_generation: str | int | None = None,
)
```

### PromptOpened

`from hermes_sdk.hooks import PromptOpened`

```python
PromptOpened(
    *,
    session_id: SessionId,
    kind: str,
    prompt_id: str | int,
    execution_generation: str | int | None = None,
    redacted_params: Arguments,
)
```

### PromptSettled

`from hermes_sdk.hooks import PromptSettled`

```python
PromptSettled(
    *,
    session_id: SessionId,
    kind: str,
    prompt_id: str | int,
    execution_generation: str | int | None = None,
    reason: str,
)
```

### ReplaceOutput

`from hermes_sdk.hooks import ReplaceOutput`

```python
ReplaceOutput(text: str)
```

### ReplaceResult

`from hermes_sdk.hooks import ReplaceResult`

```python
ReplaceResult(text: str)
```

### RequestApproval

`from hermes_sdk.hooks import RequestApproval`

```python
RequestApproval(message: str | None = None, rule_key: str | None = None)
```

### RequestId

`from hermes_sdk.hooks import RequestId`

```python
RequestId = NewType('RequestId', str)
```

### RewriteText

`from hermes_sdk.hooks import RewriteText`

```python
RewriteText(text: str)
```

### RoomActivity

`from hermes_sdk.hooks import RoomActivity`

```python
RoomActivity(
    *,
    room_id: RoomId,
    thread_id: ThreadId,
    member_id: MemberId,
    turn_id: TurnId | None = None,
    task_id: TaskId | None = None,
    execution_generation: str | int | None = None,
    kind: str,
    seq: int | None = None,
    payload_view: Arguments,
)
```

### RoomId

`from hermes_sdk.hooks import RoomId`

```python
RoomId = NewType('RoomId', str)
```

### SenderId

`from hermes_sdk.hooks import SenderId`

```python
SenderId = NewType('SenderId', str)
```

### SessionClosing

`from hermes_sdk.hooks import SessionClosing`

```python
SessionClosing(
    *,
    session_id: SessionId | None = None,
    platform: str = '',
    reason: CloseReason | None = None,
)
```

### SessionId

`from hermes_sdk.hooks import SessionId`

```python
SessionId = NewType('SessionId', str)
```

### SessionKey

`from hermes_sdk.hooks import SessionKey`

```python
SessionKey = NewType('SessionKey', str)
```

### SessionOpened

`from hermes_sdk.hooks import SessionOpened`

```python
SessionOpened(
    *,
    session_id: SessionId,
    platform: str,
    reason: Literal['create', 'resume'],
)
```

### SessionReset

`from hermes_sdk.hooks import SessionReset`

```python
SessionReset(
    *,
    session_id: SessionId | None = None,
    platform: str = '',
    reason: CloseReason | None = None,
    old_session_id: SessionId | None = None,
    new_session_id: SessionId | None = None,
)
```

### SessionStarted

`from hermes_sdk.hooks import SessionStarted`

```python
SessionStarted(
    *,
    session_id: SessionId | None = None,
    model: str,
    platform: str,
)
```

### SessionsDeleted

`from hermes_sdk.hooks import SessionsDeleted`

```python
SessionsDeleted(
    *,
    session_id: SessionId,
    reason: str,
    profile: str | None = None,
    deleted_ids: list[str] | None = None,
)
```

### SkillChanged

`from hermes_sdk.hooks import SkillChanged`

```python
SkillChanged(
    *,
    action: str,
    skill_name: str,
    provenance: Json,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    use_count: int | None = None,
    reused: bool | None = None,
    reuse_after_patch: bool | None = None,
)
```

### Skip

`from hermes_sdk.hooks import Skip`

```python
Skip(reason: str | None = None)
```

### SkipSkills

`from hermes_sdk.hooks import SkipSkills`

```python
SkipSkills()
```

### StaleClaim

`from hermes_sdk.hooks import StaleClaim`

```python
StaleClaim(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
    worker_pid: int | None = None,
    heartbeat_stale: bool,
    retry_status: str | None = None,
)
```

### SteerDrained

`from hermes_sdk.hooks import SteerDrained`

```python
SteerDrained(
    *,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    platform: str | None = None,
    text: str,
    stage: Literal['before_request', 'after_tools'],
)
```

### Stream

`from hermes_sdk.hooks import Stream`

```python
Stream(
    *,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    iteration: int,
    model: str | None = None,
    provider: str | None = None,
    surface: str | None = None,
)
```

### StreamDelta

`from hermes_sdk.hooks import StreamDelta`

```python
StreamDelta(
    *,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    iteration: int,
    model: str | None = None,
    provider: str | None = None,
    surface: str | None = None,
    kind: Literal['text', 'reasoning'],
    delta: str,
)
```

### StreamEnded

`from hermes_sdk.hooks import StreamEnded`

```python
StreamEnded(
    *,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    iteration: int,
    model: str | None = None,
    provider: str | None = None,
    surface: str | None = None,
    final_text: str,
    finished: bool,
    error: str | None = None,
)
```

### StreamStarted

`from hermes_sdk.hooks import StreamStarted`

```python
StreamStarted(
    *,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    iteration: int,
    model: str | None = None,
    provider: str | None = None,
    surface: str | None = None,
)
```

### SubagentId

`from hermes_sdk.hooks import SubagentId`

```python
SubagentId = NewType('SubagentId', str)
```

### TaskBlocked

`from hermes_sdk.hooks import TaskBlocked`

```python
TaskBlocked(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
    reason: str | None = None,
)
```

### TaskClaimed

`from hermes_sdk.hooks import TaskClaimed`

```python
TaskClaimed(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
)
```

### TaskCompleted

`from hermes_sdk.hooks import TaskCompleted`

```python
TaskCompleted(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
    summary: str | None = None,
)
```

### TaskId

`from hermes_sdk.hooks import TaskId`

```python
TaskId = NewType('TaskId', str)
```

### TaskUpdated

`from hermes_sdk.hooks import TaskUpdated`

```python
TaskUpdated(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
    changed_fields: list[str],
)
```

### TerminalOutput

`from hermes_sdk.hooks import TerminalOutput`

```python
TerminalOutput(
    *,
    command: str,
    output: str,
    returncode: int | None = None,
    env_type: str | None = None,
    task_id: TaskId | None = None,
    tool_call_id: ToolCallId | None = None,
)
```

### ThreadId

`from hermes_sdk.hooks import ThreadId`

```python
ThreadId = NewType('ThreadId', str)
```

### ToolBlock

`from hermes_sdk.hooks import ToolBlock`

```python
ToolBlock(message: str)
```

### ToolCallId

`from hermes_sdk.hooks import ToolCallId`

```python
ToolCallId = NewType('ToolCallId', str)
```

### ToolDecision

`from hermes_sdk.hooks import ToolDecision`

```python
ToolDecision: TypeAlias = ToolBlock | RequestApproval
```

### ToolFinished

`from hermes_sdk.hooks import ToolFinished`

```python
ToolFinished(
    *,
    tool_name: str,
    args: Arguments,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    tool_call_id: ToolCallId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    conversation_id: ConversationId | None = None,
    middleware_trace: list[Arguments] | None = None,
    result: Json,
    duration_ms: int | float | None = None,
    status: str | None = None,
    error_type: str | None = None,
    error_message: str | None = None,
)
```

### ToolProposed

`from hermes_sdk.hooks import ToolProposed`

```python
ToolProposed(
    *,
    tool_name: str,
    args: Arguments,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    tool_call_id: ToolCallId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    conversation_id: ConversationId | None = None,
    middleware_trace: list[Arguments] | None = None,
)
```

### ToolResultReady

`from hermes_sdk.hooks import ToolResultReady`

```python
ToolResultReady(
    *,
    tool_name: str,
    args: Arguments,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    tool_call_id: ToolCallId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    conversation_id: ConversationId | None = None,
    result: Json,
    duration_ms: int | float | None = None,
    status: str | None = None,
    error_type: str | None = None,
    error_message: str | None = None,
)
```

### ToolStarted

`from hermes_sdk.hooks import ToolStarted`

```python
ToolStarted(
    *,
    tool_name: str,
    args: Arguments,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    tool_call_id: ToolCallId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    conversation_id: ConversationId | None = None,
    middleware_trace: list[Arguments] | None = None,
)
```

### TracedCall

`from hermes_sdk.hooks import TracedCall`

```python
TracedCall(
    *,
    tool_name: str,
    args: Arguments,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    tool_call_id: ToolCallId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    conversation_id: ConversationId | None = None,
    middleware_trace: list[Arguments] | None = None,
)
```

### Transcribing

`from hermes_sdk.hooks import Transcribing`

```python
Transcribing(
    *,
    provider: str,
    model: str | None = None,
    language: str | None = None,
    prompt: str | None = None,
    source: str | None = None,
)
```

### TranscriptionOverrides

`from hermes_sdk.hooks import TranscriptionOverrides`

```python
TranscriptionOverrides(model: str | None = None, language: str | None = None, prompt: str | None = None)
```

### Turn

`from hermes_sdk.hooks import Turn`

```python
Turn(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
)
```

### TurnAction

`from hermes_sdk.hooks import TurnAction`

```python
TurnAction: TypeAlias = BlockTurn | AddContext
```

### TurnEnded

`from hermes_sdk.hooks import TurnEnded`

```python
TurnEnded(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    completed: bool | None = None,
    failed: bool | None = None,
    interrupted: bool | None = None,
    turn_exit_reason: str | None = None,
    reason: str | None = None,
    failure_class: str | None = None,
    failure_retryable: bool | None = None,
    failure_resets_at: int | float | None = None,
    failure_attempts: int | None = None,
    conversation_id: ConversationId | None = None,
)
```

### TurnId

`from hermes_sdk.hooks import TurnId`

```python
TurnId = NewType('TurnId', str)
```

### TurnInput

`from hermes_sdk.hooks import TurnInput`

```python
TurnInput(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    user_message: Json,
    conversation_history: list[Json],
    is_first_turn: bool,
    parent_session_id: SessionId | None = None,
    sender_id: SenderId | None = None,
)
```

### TurnReply

`from hermes_sdk.hooks import TurnReply`

```python
TurnReply(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    user_message: Json,
    assistant_response: str,
    conversation_history: list[Json],
    review_signals: Arguments | None = None,
)
```

### VerifyStop

`from hermes_sdk.hooks import VerifyStop`

```python
VerifyStop(
    *,
    session_id: SessionId | None = None,
    platform: str | None = None,
    model: str | None = None,
    coding: bool,
    attempt: int,
    final_response: str,
    changed_paths: list[str],
)
```

### Wait

`from hermes_sdk.hooks import Wait`

```python
Wait(
    *,
    request_id: RequestId,
    kind: str,
    session_id: SessionId | None = None,
    session_key: SessionKey | None = None,
    platform: str | None = None,
    prompt: str,
    questions: list[ClarifyQuestion] | None = None,
)
```

### WorkerExited

`from hermes_sdk.hooks import WorkerExited`

```python
WorkerExited(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
    worker_pid: int | None = None,
    exit_kind: str,
    exit_code: int | None = None,
    outcome: str,
    retry_status: str | None = None,
)
```

### WorkerSpawned

`from hermes_sdk.hooks import WorkerSpawned`

```python
WorkerSpawned(
    *,
    profile_name: str,
    board: str | None = None,
    task_id: TaskId,
    assignee: str | None = None,
    run_id: int | None = None,
    worker_pid: int | None = None,
)
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `InvalidResult` | — | Invalid SDK result; never include the supplied value in diagnostics. |
| `Job` | — | Fields shared by Kanban task events. |
| `Json` | — | A JSON value in plain Python containers. |
| `LoopStopped` | — | A running turn that was interrupted. |
| `MemberId` | — | Identifies one member of a Group Chat room. |
| `ModifyArgs` | — | Merge `patch` into the tool's arguments. |
| `Notice` | — | Show `text` to the user when the session closes. |
| `OutputHook` | `snapshot`, `restore` | A nonempty reply replaces the text seen by the next subscriber. |
| `PlatformEvent` | — | A platform event other than a message, in a normalized form. |
| `PluginId` | — | Identifies an installed plugin. |
| `Prompt` | — | Fields shared by session prompt events. |
| `PromptOpened` | — | A prompt shown to a session's viewers, with secrets redacted. |
| `PromptSettled` | — | A prompt that is no longer open, and why. |
| `ReplaceOutput` | — | Replace the captured terminal output. |
| `ReplaceResult` | — | Replace the tool result the model receives. |
| `RequestApproval` | — | Ask the user to approve the tool call. |
| `RequestId` | — | Pairs an approval or input request with its outcome. |
| `RewriteText` | — | Replace the incoming message's text and continue. |
| `RoomActivity` | — | One runtime event from a Group Chat member's turn. |
| `RoomId` | — | Identifies a Group Chat room. |
| `SenderId` | — | Identifies the user who sent the message, as the platform reports it. |
| `SessionClosing` | — | The conversation being torn down and why. |
| `SessionId` | — | Identifies one stored session. |
| `SessionKey` | — | Identifies the chat or client a session is routed to. |
| `SessionOpened` | — | A session a client created or resumed. |
| `SessionReset` | — | The old and new session IDs of a reset chat. |
| `SessionStarted` | — | A new session's first turn. |
| `SessionsDeleted` | — | The deleted or archived session and the IDs removed with it. |
| `SkillChanged` | — | A recorded change in one skill's usage. |
| `Skip` | — | Drop the incoming message without a reply or a turn. |
| `SkipSkills` | — | Skip automatic skill review without suppressing memory review. |
| `StaleClaim` | — | A task reclaimed after its claim expired. |
| `SteerDrained` | — | Steer text the running turn just took in as a user row, before its next model request (`before_request`) or right after a tool batch (`after_tools`). |
| `Stream` | — | Fields shared by streaming events. |
| `StreamDelta` | — | One piece of streamed text or reasoning. |
| `StreamEnded` | — | The full text of a streamed response, or the error that ended it. |
| `StreamStarted` | — | A streamed model response began. |
| `SubagentId` | — | Identifies one delegated child agent. |
| `TaskBlocked` | — | A blocked task and the reason. |
| `TaskClaimed` | — | A task claimed by the dispatcher. |
| `TaskCompleted` | — | A completed task and its summary. |
| `TaskId` | — | Identifies a unit of work: a tool's task, a room task or a Kanban task. |
| `TaskUpdated` | — | A changed task. |
| `TerminalOutput` | — | Captured command output. |
| `ThreadId` | — | Identifies a thread within a Group Chat room. |
| `ToolBlock` | — | Refuse the tool call. |
| `ToolCallId` | — | Identifies one tool call from the model. |
| `ToolDecision` | — | Answers accepted by `tool.before_call`. |
| `ToolFinished` | — | A completed, failed or blocked tool call with its result. |
| `ToolProposed` | — | A tool call the model asked for, before it runs. |
| `ToolResultReady` | — | A tool result before it joins the conversation. |
| `ToolStarted` | — | A tool call that passed its checks and is about to run. |
| `TracedCall` | — | A tool call with the middleware edits applied to it. |
| `Transcribing` | — | A speech-to-text request about to run. |
| `TranscriptionOverrides` | — | Change the model, language or prompt of one transcription. |
| `Turn` | — | Fields shared by turn events. |
| `TurnAction` | — | Answers accepted by `turn.before_start`. |
| `TurnEnded` | — | How a turn ended: completed, failed or interrupted. |
| `TurnId` | — | Identifies one turn within a session. |
| `TurnInput` | — | The user's message and history at the start of a turn. |
| `TurnReply` | — | The user's message and the assistant's final reply. |
| `VerifyStop` | — | A turn that edited files and is about to finish. |
| `Wait` | — | Fields shared by human input events. |
| `WorkerExited` | — | A worker whose process is gone, and what happens to its task. |
| `WorkerSpawned` | — | A worker that started on a task. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures of the top-level declarations (member signatures are omitted) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/hook-types (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Hook events and results (1/2)](./python-sdk-hook-types-1.md)
- [Write a Python plugin](./python-sdk-guide.md)
