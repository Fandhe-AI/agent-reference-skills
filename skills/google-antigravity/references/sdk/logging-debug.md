---
source: https://antigravity.google/docs/sdk/observability
---

# Logging and debug diagnostics (DebugConfig)

The SDK logs under the standard Python `"google.antigravity"` logger hierarchy. Configure it directly or pass `debug_config` on any `AgentConfig` subclass.

## Signature / Usage

```python
import logging
from google.antigravity import LocalAgentConfig
from google.antigravity.connections.connection import DebugConfig

# Option 1: Standard Python logging (for example, INFO in staging/production)
logging.basicConfig(level=logging.INFO)
logging.getLogger("google.antigravity").setLevel(logging.INFO)

# Option 2: Shorthand boolean enables DebugConfig() (sets logger level to DEBUG)
quick_debug = LocalAgentConfig(debug_config=True)

# Option 3: Explicit DebugConfig for fine-grained control
custom_debug = LocalAgentConfig(
    debug_config=DebugConfig(
        enable_server_side_tracing=True,
        logging_level=logging.INFO,
    ),
)
```

## Options / Props

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `enable_server_side_tracing` | `bool` | `True` | Ignored on local agent configs (`LocalAgentConfig`, `LiteRTAgentConfig`, `LocalOpenAIAgentConfig`). |
| `logging_level` | `int \| str \| None` | `logging.DEBUG` | Level for the `google.antigravity` logger (`int`, level name `str`, or `None` to leave logger levels unchanged). `apply_logging() -> None` applies it. |

## Notes

- `DebugConfig` sets the `"google.antigravity"` logger level immediately when instantiated. Configure a standard Python logging handler such as `logging.basicConfig()` so `DEBUG` and `INFO` records are emitted.
- Combine logging with `@hooks.post_tool_call`, `@hooks.on_tool_error`, or `@hooks.on_compaction` for structured application audit trails.
- Source: https://antigravity.google/docs/sdk/observability (retrieved 2026-12-07)

## Related

- [opentelemetry.md](./opentelemetry.md)
- [hooks.md](./hooks.md)
