# Python plugin SDK: Hook events and results (1/2)

## Signature / Usage

Every event except `ModelOutput` also has `present` and `empty_ids`. See `Event`.

### ModelOutput

`from hermes_sdk import ModelOutput` or `from hermes_sdk.hooks import ModelOutput`

```python
ModelOutput(
    response_text: str,
    session_id: str,
    model: str,
    platform: str,
    turn_id: str | None,
)
```

### AddContext

`from hermes_sdk.hooks import AddContext`

```python
AddContext(text: str)
```

### Admitted

`from hermes_sdk.hooks import Admitted`

```python
Admitted(
    *,
    session_key: SessionKey,
    platform: str,
    source_view: Arguments,
    message_id: str | int | None = None,
    text: str,
)
```

### Allow

`from hermes_sdk.hooks import Allow`

```python
Allow()
```

### ApiFailed

`from hermes_sdk.hooks import ApiFailed`

```python
ApiFailed(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    base_url: str | None = None,
    api_request_id: ApiRequestId | None = None,
    provider: str,
    api_mode: str | None = None,
    api_call_count: int,
    started_at: int | float,
    ended_at: int | float,
    api_duration: int | float,
    status_code: int | None = None,
    retry_count: int | None = None,
    max_retries: int | None = None,
    retryable: bool | None = None,
    reason: str | None = None,
    error: Arguments,
    request_preview: Arguments | None = None,
)
```

### ApiReceived

`from hermes_sdk.hooks import ApiReceived`

```python
ApiReceived(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    base_url: str | None = None,
    api_request_id: ApiRequestId | None = None,
    provider: str,
    api_mode: str | None = None,
    api_call_count: int,
    started_at: int | float,
    ended_at: int | float,
    first_chunk_at: int | float | None = None,
    api_duration: int | float,
    finish_reason: str | None = None,
    message_count: int,
    response_model: str | None = None,
    response_preview: Arguments | None = None,
    usage: Arguments | None = None,
    cost: UsageCost | None = None,
    context_length: int | None = None,
    assistant_message: Arguments,
    assistant_content_chars: int,
    assistant_tool_call_count: int,
    moa_references: Json = None,
)
```

### ApiRequestId

`from hermes_sdk.hooks import ApiRequestId`

```python
ApiRequestId = NewType('ApiRequestId', str)
```

### ApiSending

`from hermes_sdk.hooks import ApiSending`

```python
ApiSending(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    base_url: str | None = None,
    api_request_id: ApiRequestId | None = None,
    provider: str,
    api_mode: str | None = None,
    api_call_count: int,
    started_at: int | float,
    user_message: Json,
    conversation_history: list[Json],
    retry_count: int,
    request_messages: list[Json],
    system_prompt: Json = None,
    message_count: int,
    tool_count: int,
    approx_input_tokens: int,
    request_char_count: int,
    max_tokens: int | None = None,
    middleware_trace: list[Arguments] | None = None,
    request_preview: Arguments | None = None,
)
```

### Approval

`from hermes_sdk.hooks import Approval`

```python
Approval(
    *,
    session_key: SessionKey | None = None,
    surface: str,
    command: str,
    description: str | None = None,
    pattern_key: str | None = None,
    pattern_keys: list[str] | None = None,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    tool_call_id: ToolCallId | None = None,
    tool_name: str | None = None,
    coalesced: bool | None = None,
    request_id: RequestId | None = None,
)
```

### ApprovalReported

`from hermes_sdk.hooks import ApprovalReported`

```python
ApprovalReported(
    *,
    session_key: SessionKey | None = None,
    surface: str,
    command: str,
    description: str | None = None,
    pattern_key: str | None = None,
    pattern_keys: list[str] | None = None,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    tool_call_id: ToolCallId | None = None,
    tool_name: str | None = None,
    coalesced: bool | None = None,
    request_id: RequestId | None = None,
    choice: str,
    decided_by: str | None = None,
    cancelled: Json = None,
)
```

### ApprovalRequested

`from hermes_sdk.hooks import ApprovalRequested`

```python
ApprovalRequested(
    *,
    session_key: SessionKey | None = None,
    surface: str,
    command: str,
    description: str | None = None,
    pattern_key: str | None = None,
    pattern_keys: list[str] | None = None,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    tool_call_id: ToolCallId | None = None,
    tool_name: str | None = None,
    coalesced: bool | None = None,
    request_id: RequestId | None = None,
)
```

### Arguments

`from hermes_sdk.hooks import Arguments`

```python
Arguments: TypeAlias = dict[str, Json]
```

### Attempt

`from hermes_sdk.hooks import Attempt`

```python
Attempt(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    base_url: str | None = None,
    api_request_id: ApiRequestId | None = None,
    provider: str,
    api_mode: str | None = None,
    api_call_count: int,
    started_at: int | float,
)
```

### Aux

`from hermes_sdk.hooks import Aux`

```python
Aux(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    base_url: str | None = None,
    api_request_id: ApiRequestId | None = None,
    provider: str,
    api_mode: str | None = None,
    api_call_count: int,
    started_at: int | float,
    aux_task: str,
    retry_count: int,
    streaming: bool,
    message_count: int,
    plugin_id: PluginId | None = None,
)
```

### AuxFinished

`from hermes_sdk.hooks import AuxFinished`

```python
AuxFinished(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    base_url: str | None = None,
    api_request_id: ApiRequestId | None = None,
    provider: str,
    api_mode: str | None = None,
    api_call_count: int,
    started_at: int | float,
    aux_task: str,
    retry_count: int,
    streaming: bool,
    message_count: int,
    plugin_id: PluginId | None = None,
    ended_at: int | float,
    api_duration: int | float,
    error: str | None = None,
    error_type: str | None = None,
    finish_reason: str | None = None,
    response_model: str | None = None,
    usage: Arguments | None = None,
    cost: UsageCost | None = None,
    response_preview: Arguments | None = None,
    assistant_content_chars: int,
    assistant_tool_call_count: int,
)
```

### AuxSending

`from hermes_sdk.hooks import AuxSending`

```python
AuxSending(
    *,
    session_id: SessionId | None = None,
    task_id: TaskId | None = None,
    turn_id: TurnId | None = None,
    model: str | None = None,
    platform: str | None = None,
    base_url: str | None = None,
    api_request_id: ApiRequestId | None = None,
    provider: str,
    api_mode: str | None = None,
    api_call_count: int,
    started_at: int | float,
    aux_task: str,
    retry_count: int,
    streaming: bool,
    message_count: int,
    plugin_id: PluginId | None = None,
    request_messages: list[Json],
    system_prompt: Json = None,
    tool_count: int,
    approx_input_tokens: int,
    request_char_count: int,
    max_tokens: int | None = None,
    request_preview: Arguments | None = None,
)
```

### BackgroundReview

`from hermes_sdk.hooks import BackgroundReview`

```python
BackgroundReview(
    *,
    model: str | None,
    provider: str | None,
    routed: bool,
    parent_model: str | None,
    parent_provider: str | None,
    review_memory: bool,
    session_id: SessionId | None = None,
    platform: str | None = None,
)
```

### BlockTurn

`from hermes_sdk.hooks import BlockTurn`

```python
BlockTurn(message: str)
```

### Call

`from hermes_sdk.hooks import Call`

```python
Call(
    *,
    tool_name: str,
    args: Arguments,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    tool_call_id: ToolCallId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    conversation_id: ConversationId | None = None,
)
```

### Child

`from hermes_sdk.hooks import Child`

```python
Child(
    *,
    parent_session_id: SessionId | None = None,
    parent_turn_id: TurnId | None = None,
    child_session_id: SessionId | None = None,
    child_role: str | None = None,
)
```

### ChildFinished

`from hermes_sdk.hooks import ChildFinished`

```python
ChildFinished(
    *,
    parent_session_id: SessionId | None = None,
    parent_turn_id: TurnId | None = None,
    child_session_id: SessionId | None = None,
    child_role: str | None = None,
    child_summary: Json = None,
    child_status: str | None = None,
    tool_call_history: list[Arguments],
    duration_ms: int | float,
)
```

### ChildRequested

`from hermes_sdk.hooks import ChildRequested`

```python
ChildRequested(
    *,
    parent_session_id: SessionId | None = None,
    parent_turn_id: TurnId | None = None,
    child_session_id: SessionId | None = None,
    child_role: str | None = None,
    parent_subagent_id: SubagentId | None = None,
    child_subagent_id: SubagentId,
    child_goal: str,
)
```

### ClarifyQuestion

`from hermes_sdk.hooks import ClarifyQuestion`

```python
class ClarifyQuestion(TypedDict):
    id: str
    question: str
    choices: list[str]
    multi_select: bool
```

### Classification

`from hermes_sdk.hooks import Classification`

```python
Classification(
    reason: FailoverReason,
    retryable: bool | None = None,
    should_compress: bool | None = None,
    should_rotate_credential: bool | None = None,
    should_fallback: bool | None = None,
    message: str | None = None,
    error_context: Mapping[str, InputJson] | None = None,
)
```

### ClassifyFailure

`from hermes_sdk.hooks import ClassifyFailure`

```python
ClassifyFailure(
    *,
    provider: str,
    model: str,
    status_code: int | None = None,
    error_type: str,
    error_code: str,
    message: str,
    body_preview: Arguments,
    approx_tokens: int,
    context_length: int,
    num_messages: int,
)
```

### CloseReason

`from hermes_sdk.hooks import CloseReason`

```python
CloseReason: TypeAlias = Literal['shutdown', 'new_session', 'expired', 'closed']
```

### CommandSeen

`from hermes_sdk.hooks import CommandSeen`

```python
CommandSeen(
    *,
    surface: str,
    command: str,
    alias_used: str,
    args_raw: str,
    session_key: SessionKey | None = None,
    platform: str | None = None,
)
```

### Compacted

`from hermes_sdk.hooks import Compacted`

```python
Compacted(
    *,
    session_id: SessionId,
    old_session_id: SessionId | None = None,
    kind: str | None = None,
    reason: str | None = None,
    before_tokens: int | None = None,
    after_tokens: int | None = None,
    messages_removed: int | None = None,
)
```

### ContinueTurn

`from hermes_sdk.hooks import ContinueTurn`

```python
ContinueTurn(message: str)
```

### ConversationId

`from hermes_sdk.hooks import ConversationId`

```python
ConversationId = NewType('ConversationId', str)
```

### CuratorFinished

`from hermes_sdk.hooks import CuratorFinished`

```python
CuratorFinished(*, dry_run: bool)
```

### DispatchTick

`from hermes_sdk.hooks import DispatchTick`

```python
DispatchTick(
    *,
    profile_name: str,
    board: str | None = None,
    dry_run: bool,
    outcome: str,
    result: Arguments,
)
```

### Event

`from hermes_sdk.hooks import Event`

```python
Event(*, present: frozenset[str] = frozenset(), empty_ids: frozenset[str] = frozenset())
```

### FailoverReason

`from hermes_sdk.hooks import FailoverReason`

```python
class FailoverReason(StrEnum):
    auth = 'auth'
    auth_permanent = 'auth_permanent'
    billing = 'billing'
    rate_limit = 'rate_limit'
    upstream_rate_limit = 'upstream_rate_limit'
    upstream_blocked = 'upstream_blocked'
    region_blocked = 'region_blocked'
    overloaded = 'overloaded'
    server_error = 'server_error'
    timeout = 'timeout'
    ssl_cert_verification = 'ssl_cert_verification'
    context_overflow = 'context_overflow'
    payload_too_large = 'payload_too_large'
    image_too_large = 'image_too_large'
    image_corrupt = 'image_corrupt'
    model_not_found = 'model_not_found'
    provider_policy_blocked = 'provider_policy_blocked'
    data_policy_denied = 'data_policy_denied'
    content_policy_blocked = 'content_policy_blocked'
    guardrail_blocked = 'guardrail_blocked'
    model_entitlement = 'model_entitlement'
    incomplete_response = 'incomplete_response'
    format_error = 'format_error'
    role_alternation = 'role_alternation'
    invalid_encrypted_content = 'invalid_encrypted_content'
    multimodal_tool_content_unsupported = 'multimodal_tool_content_unsupported'
    reasoning_mandatory = 'reasoning_mandatory'
    reasoning_configuration = 'reasoning_configuration'
    thinking_signature = 'thinking_signature'
    long_context_tier = 'long_context_tier'
    oauth_long_context_beta_forbidden = 'oauth_long_context_beta_forbidden'
    llama_cpp_grammar_pattern = 'llama_cpp_grammar_pattern'
    unknown = 'unknown'
```

### GatewayAction

`from hermes_sdk.hooks import GatewayAction`

```python
GatewayAction: TypeAlias = Skip | RewriteText | Allow
```

### Handled

`from hermes_sdk.hooks import Handled`

```python
Handled(reply: str | None = None)
```

### Hook

`from hermes_sdk.hooks import Hook`

```python
Hook(
    name: str,
    event: type[_E_co],
    actions: tuple[type, ...] = (),
    phase: Literal['observe', 'transform', 'edit', 'decide'] = 'observe',
)
```

### HumanWaitEnded

`from hermes_sdk.hooks import HumanWaitEnded`

```python
HumanWaitEnded(
    *,
    request_id: RequestId,
    kind: str,
    session_id: SessionId | None = None,
    session_key: SessionKey | None = None,
    platform: str | None = None,
    prompt: str,
    questions: list[ClarifyQuestion] | None = None,
    outcome: str,
)
```

### HumanWaitStarted

`from hermes_sdk.hooks import HumanWaitStarted`

```python
HumanWaitStarted(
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

### Inbound

`from hermes_sdk.hooks import Inbound`

```python
Inbound(
    *,
    ingress_variant: Literal['messaging', 'producer', 'unknown'],
    source_view: Arguments,
    message_id: str | int | None = None,
    text: str,
    kind: str | None = None,
    media_descriptors: list[str] | None = None,
    reply_ref: str | int | None = None,
)
```

### InputJson

`from hermes_sdk.hooks import InputJson`

```python
InputJson: TypeAlias = bool | int | float | str | None | list['InputJson'] | tuple['InputJson', ...] | Mapping[str, 'InputJson']
```

### InterimMessage

`from hermes_sdk.hooks import InterimMessage`

```python
InterimMessage(
    *,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    iteration: int,
    model: str | None = None,
    provider: str | None = None,
    surface: str | None = None,
    text: str,
    already_streamed: bool,
)
```

### InterruptedCleanup

`from hermes_sdk.hooks import InterruptedCleanup`

```python
InterruptedCleanup(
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

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `ModelOutput` | — | The assistant reply before Hermes stores it for the turn. |
| `AddContext` | — | Append `text` to this turn's user message. |
| `Admitted` | — | An authorized message about to start an agent turn. |
| `Allow` | — | Let the incoming message through to the normal authorization checks. |
| `ApiFailed` | — | A failed model attempt with its error and retry state. |
| `ApiReceived` | — | A model response with timing, usage and cost. |
| `ApiRequestId` | — | Identifies one model request within a turn. |
| `ApiSending` | — | A model request about to be sent. |
| `Approval` | — | Fields shared by approval events. |
| `ApprovalReported` | — | How an approval ended. |
| `ApprovalRequested` | — | An approval Hermes is about to request. |
| `Arguments` | — | A JSON object, such as a tool's arguments. |
| `Attempt` | — | A model attempt. |
| `Aux` | — | Fields shared by auxiliary model events. |
| `AuxFinished` | — | An auxiliary model attempt that returned or raised. |
| `AuxSending` | — | An auxiliary model request about to be sent. |
| `BackgroundReview` | — | An automatic review about to run, with its own model and the parent's. |
| `BlockTurn` | — | End the turn before any model request and show `message` as the reply. |
| `Call` | — | Fields shared by tool call events. |
| `Child` | — | Fields shared by subagent events. |
| `ChildFinished` | — | A finished child agent's summary, status and tool calls. |
| `ChildRequested` | — | A child agent about to run its goal. |
| `ClarifyQuestion` | — | One question of a clarify prompt as the person sees it, secrets redacted. |
| `Classification` | — | Claim a failed model call and override how Hermes recovers. |
| `ClassifyFailure` | — | The parsed error of a failed model call. |
| `CloseReason` | — | Why a session closed: the host process is exiting, the user started a new session, the host reclaimed an idle session, or the session closed for any other reason (a viewer closed it, a transport dropped, a resume replaced it). |
| `CommandSeen` | — | A recognized slash command and its raw arguments. |
| `Compacted` | — | A committed compaction with its token counts, where known. |
| `ContinueTurn` | — | Keep the turn going with `message` as its next instruction. |
| `ConversationId` | — | The conversation's first session ID. |
| `CuratorFinished` | — | A finished curator pass. |
| `DispatchTick` | — | One dispatcher pass. |
| `Event` | — | Base of hook events other than `ModelOutput`. |
| `FailoverReason` | — | Why a model call failed. |
| `GatewayAction` | — | Answers accepted by `gateway.before_dispatch`. |
| `Handled` | — | Consume the message without an agent turn. |
| `Hook` | `snapshot`, `restore` | A typed subscription target. |
| `HumanWaitEnded` | — | A finished wait and its `outcome`. |
| `HumanWaitStarted` | — | A wait for a person that is about to begin. |
| `Inbound` | — | A message arriving at the gateway, before admission. |
| `InputJson` | — | A JSON value a plugin may return. |
| `InterimMessage` | — | Assistant text shown before the final reply. |
| `InterruptedCleanup` | — | A `TurnEnded` from an interrupted exit that supplied no turn ID or exit reason. |

## Notes

- The one official page is split into two files to keep each file under 30 KB.
- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures of the top-level declarations (member signatures are omitted) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/hook-types (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Hook events and results (2/2)](./python-sdk-hook-types-2.md)
- [Write a Python plugin](./python-sdk-guide.md)
