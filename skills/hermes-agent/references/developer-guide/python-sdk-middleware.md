# Python plugin SDK: Middleware

## Signature / Usage

Synchronous request rewrites and execution wrappers, in registration order.
Request handlers receive (ctx, event). Execution handlers also receive a single-use
next_call. Return its exact Forward to preserve even a provider-owned stream.
Every event except `ModelOutput` also has `present` and `empty_ids`. See `Event`.

### BlockRequest

`from hermes_sdk.middleware import BlockRequest`

```python
BlockRequest(message: str)
```

### DownstreamFailed

`from hermes_sdk.middleware import DownstreamFailed`

```python
class DownstreamFailed(Exception): ...
```

### Effort

`from hermes_sdk.middleware import Effort`

```python
Effort = Literal['none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max']
```

### EffortCarrier

`from hermes_sdk.middleware import EffortCarrier`

```python
EffortCarrier = Literal['reasoning_effort', 'reasoning', 'output_config', 'extra_body.reasoning_effort', 'extra_body.reasoning']
```

### EffortEdit

`from hermes_sdk.middleware import EffortEdit`

```python
EffortEdit(effort: Effort | None, carrier: EffortCarrier | None = None, enabled: bool | None = None)
```

### Forward

`from hermes_sdk.middleware import Forward`

```python
Forward(value: Json | Unavailable, lossy: bool = False)
```

### Middleware

`from hermes_sdk.middleware import Middleware`

```python
Middleware(name: str, event: type[ToolRequest | ModelRequest], execution: bool)
```

### MiddlewareContext

`from hermes_sdk.middleware import MiddlewareContext`

```python
MiddlewareContext(plugin_id: str, session: SessionService, services: Services)
```

### ModelExecution

`from hermes_sdk.middleware import ModelExecution`

```python
ModelExecution(
    *,
    request: Arguments,
    original_request: Arguments,
    has_private_fields: bool = False,
    route_locality: Literal['loopback', 'private', 'remote'] | None = None,
    effort_carrier: EffortCarrier | None = None,
    effort: str | None = None,
    reasoning_enabled: bool | None = None,
    base_url: str | None = None,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    platform: str | None = None,
    model: str | None = None,
    provider: str | None = None,
    api_mode: str | None = None,
    api_call_count: int | None = None,
    middleware_trace: list[Arguments] | None = None,
)
```

### ModelRequest

`from hermes_sdk.middleware import ModelRequest`

```python
ModelRequest(
    *,
    request: Arguments,
    original_request: Arguments,
    has_private_fields: bool = False,
    route_locality: Literal['loopback', 'private', 'remote'] | None = None,
    effort_carrier: EffortCarrier | None = None,
    effort: str | None = None,
    reasoning_enabled: bool | None = None,
    base_url: str | None = None,
    task_id: TaskId | None = None,
    session_id: SessionId | None = None,
    turn_id: TurnId | None = None,
    api_request_id: ApiRequestId | None = None,
    platform: str | None = None,
    model: str | None = None,
    provider: str | None = None,
    api_mode: str | None = None,
    api_call_count: int | None = None,
    middleware_trace: list[Arguments] | None = None,
)
```

### Next

`from hermes_sdk.middleware import Next`

```python
class Next(Protocol): ...
```

```python
Next.__call__(replacement: Mapping[str, InputJson] | None = None, /) -> Forward
```

### ReplaceArgs

`from hermes_sdk.middleware import ReplaceArgs`

```python
ReplaceArgs(
    args: Mapping[str, InputJson],
    *,
    source: str | None = None,
    reason: str | None = None,
    name: str | None = None,
)
```

### ReplaceRequest

`from hermes_sdk.middleware import ReplaceRequest`

```python
ReplaceRequest(
    request: Mapping[str, InputJson],
    reasoning: EffortEdit | None = None,
    *,
    source: str | None = None,
    reason: str | None = None,
    name: str | None = None,
)
```

### Return

`from hermes_sdk.middleware import Return`

```python
Return(value: InputJson)
```

### ToolExecution

`from hermes_sdk.middleware import ToolExecution`

```python
ToolExecution(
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
    original_args: Arguments,
    route: str | None = None,
)
```

### ToolRequest

`from hermes_sdk.middleware import ToolRequest`

```python
ToolRequest(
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
    original_args: Arguments,
)
```

### Unavailable

`from hermes_sdk.middleware import Unavailable`

```python
Unavailable()
```

### llm_execution

`from hermes_sdk.middleware import llm_execution`

```python
llm_execution: Middleware[Callable[[MiddlewareContext, ModelExecution, Next], Forward]] = Middleware('llm_execution', ModelExecution, True)
```

### llm_request

`from hermes_sdk.middleware import llm_request`

```python
llm_request: Middleware[Callable[[MiddlewareContext, ModelRequest], BlockRequest | ReplaceRequest | None]] = Middleware('llm_request', ModelRequest, False)
```

### tool_execution

`from hermes_sdk.middleware import tool_execution`

```python
tool_execution: Middleware[Callable[[MiddlewareContext, ToolExecution, Next], Forward | Return]] = Middleware('tool_execution', ToolExecution, True)
```

### tool_request

`from hermes_sdk.middleware import tool_request`

```python
tool_request: Middleware[Callable[[MiddlewareContext, ToolRequest], ReplaceArgs | None]] = Middleware('tool_request', ToolRequest, False)
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `BlockRequest` | — | Refuse this model request before any provider attempt, including fallback. |
| `DownstreamFailed` | — | Execution failed. |
| `Effort` | — | Reasoning levels a request can ask for. |
| `EffortCarrier` | — | The request field that holds the reasoning level. |
| `EffortEdit` | — | Set or remove effort in one reasoning carrier. |
| `Forward` | — | Detached result view. |
| `Middleware` | — | A typed registration target for Plugin.middleware. |
| `MiddlewareContext` | — | The plugin receiving this call and the session making it. |
| `ModelExecution` | — | One physical model attempt, including the request rewrite trace. |
| `ModelRequest` | — | Editable model fields only. |
| `Next` | `__call__` | Run the rest of this invocation once, optionally replacing visible inputs. |
| `ReplaceArgs` | — | Replace the complete tool argument object before validation and approval. |
| `ReplaceRequest` | — | Replace the visible model fields while retaining private transport options. |
| `Return` | — | Substitute a tool result, with or without running the tool first. |
| `ToolExecution` | — | A dispatch through the tool's authorization and execution chain. |
| `ToolRequest` | — | Effective arguments before checks, alongside the model's original arguments. |
| `Unavailable` | — | An opaque result can be forwarded but not inspected. |
| `llm_execution` | — | Wrap a model attempt and forward the provider-owned reply unchanged. |
| `llm_request` | — | Rewrite visible model inputs, block the request, or return None to abstain. |
| `tool_execution` | — | Wrap or substitute a tool dispatch. |
| `tool_request` | — | Rewrite arguments before policy checks, or return None to abstain. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/middleware (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
