# Python plugin SDK: Context engines

## Signature / Usage

### MEMORY_CONTEXT_MAX_CHARS

`from hermes_sdk.context import MEMORY_CONTEXT_MAX_CHARS`

```python
MEMORY_CONTEXT_MAX_CHARS = 6000
```

### CompactionEnded

`from hermes_sdk.context import CompactionEnded`

```python
CompactionEnded(started: CompactionStarted, committed: bool, session_id: str)
```

### CompactionProgressText

`from hermes_sdk.context import CompactionProgressText`

```python
class CompactionProgressText(str): ...
```

### CompactionStarted

`from hermes_sdk.context import CompactionStarted`

```python
CompactionStarted(
    attempt_id: str,
    owner: ContextOwner,
    trigger: str,
    messages: tuple[MessageView, ...],
    approx_tokens: int | None,
    focus_topic: str | None,
)
```

### ContextOwner

`from hermes_sdk.context import ContextOwner`

```python
ContextOwner(
    session_id: str,
    parent_session_id: str | None,
    role: OwnerRole,
    delegate_depth: int,
)
```

### EngineHost

`from hermes_sdk.context import EngineHost`

```python
@dataclass(frozen=True, slots=True)
class EngineHost: ...
```

```python
EngineHost.owner() -> ContextOwner
```

```python
EngineHost.stock_compressor() -> ContextEngine
```

### MessageView

`from hermes_sdk.context import MessageView`

```python
MessageView: TypeAlias = Mapping[str, SnapshotValue]
```

### OwnerRole

`from hermes_sdk.context import OwnerRole`

```python
class OwnerRole(StrEnum):
    PRIMARY = 'primary'
    SUBAGENT = 'subagent'
    BACKGROUND_REVIEW = 'background_review'
```

### SnapshotValue

`from hermes_sdk.context import SnapshotValue`

```python
SnapshotValue: TypeAlias = str | int | float | bool | None | tuple['SnapshotValue', ...] | Mapping[str, 'SnapshotValue']
```

### TurnSnapshot

`from hermes_sdk.context import TurnSnapshot`

```python
TurnSnapshot(
    messages: tuple[MessageView, ...],
    usage: MessageView | None,
    turn_id: str | None = None,
    task_id: str | None = None,
    api_call_count: int = 0,
    interrupted: bool = False,
    failed: bool = False,
    turn_exit_reason: str | None = None,
)
```

### sanitize_memory_context

`from hermes_sdk.context import sanitize_memory_context`

```python
sanitize_memory_context(memory_context: str) -> str
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `MEMORY_CONTEXT_MAX_CHARS` | — | Longest memory context `sanitize_memory_context` returns whole. |
| `CompactionEnded` | — | Whether the host kept the rows `compress()` returned for `started` as `session_id`'s history. |
| `CompactionProgressText` | — | A status line its producer marks as compaction in progress (the lifecycle status kind stays). |
| `CompactionStarted` | — | The host is about to call `compress()` with `messages` for one compaction attempt. |
| `ContextOwner` | — | The agent an engine instance serves, as the host sees it at the moment of the read. |
| `EngineHost` | `owner`, `stock_compressor` | The local factory and the isolated operations are mutually exclusive. |
| `MessageView` | — | A read-only copy of one message. |
| `OwnerRole` | — | What the agent served by an engine instance is doing. |
| `SnapshotValue` | — | A read-only JSON value in a snapshot. |
| `TurnSnapshot` | — | A finalized turn: its messages, usage and how it ended. |
| `sanitize_memory_context` | — | Prepare provider context for a context-engine/LLM egress boundary. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/context (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
