# Python plugin SDK: Memory providers

## Signature / Usage

### MemoryMessage

`from hermes_sdk.memory import MemoryMessage`

```python
MemoryMessage(role: str, text: str)
```

### MemoryStore

`from hermes_sdk.memory import MemoryStore`

```python
class MemoryStore(Protocol): ...
```

```python
MemoryStore.recent(limit: int = 20) -> tuple[MemoryMessage, ...]
```

### RecallStatus

`from hermes_sdk.memory import RecallStatus`

```python
RecallStatus(provider_label: str, count: int, glyph: str = INDICATOR_GLYPH)
```

### is_trivial_prompt

`from hermes_sdk.memory import is_trivial_prompt`

```python
is_trivial_prompt(text: Optional[str]) -> bool
```

### spawn_context_thread

`from hermes_sdk.memory import spawn_context_thread`

```python
spawn_context_thread(target: Callable[..., Any], *, name: str, daemon: bool = True, args: tuple = (), kwargs: Optional[dict[str, Any]] = None) -> threading.Thread
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `MemoryMessage` | — | One user or assistant message from the session. |
| `MemoryStore` | `recent` | Read-only history of the session a memory provider is bound to. |
| `RecallStatus` | — | What the last prefetch injected, for the deterministic recall indicator (`MemoryManager.describe_recall`). |
| `is_trivial_prompt` | — | True for empty input, slash commands and bare greetings/acknowledgements (skipping recall saves a round-trip and keeps stale context from derailing one-word replies). |
| `spawn_context_thread` | — | Unstarted thread running *target* under the spawner's contextvars (see `ctx_bound`). |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/memory (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
