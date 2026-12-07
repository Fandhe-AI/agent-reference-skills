---
source: https://antigravity.google/docs/sdk/models
---

# Fluent configuration presets (.lightweight() and .eval())

Every `AgentConfig` subclass exposes `.lightweight()` and `.eval()`. Both return a modified copy and preserve fields you explicitly passed on the original instance.

## Signature / Usage

```python
from google.antigravity import (
    CompactionConfig,
    LocalAgentConfig,
    LocalOpenAIAgentConfig,
    ThinkingLevel,
)

# Small-context preset with a custom compaction override preserved
local_config = LocalOpenAIAgentConfig(
    model="gemma4:26b",
    base_url="http://localhost:11434/v1",
    compaction_config=CompactionConfig(token_threshold=32768),
).lightweight()

# Standardized evaluation preset (autonomous tools, benchmark retries, HIGH thinking)
eval_config = LocalAgentConfig(
    workspaces=["/tmp/eval-task"],
).eval()

# Override the eval thinking level, or pass None to keep existing ModelTarget options
medium_eval_config = LocalAgentConfig().eval(
    thinking_level=ThinkingLevel.MEDIUM
)
```

## Options / Props

| Setting | `.lightweight()` | `.eval(thinking_level=ThinkingLevel.HIGH)` |
| --- | --- | --- |
| Built-in tools | `enabled_tools=BuiltinTools.minimal()` (`run_command`, `view_file`, `create_file`, `edit_file`) | `disabled_tools=[BuiltinTools.GENERATE_IMAGE]` (skipped if you set `enabled_tools`) |
| Agent behavior | `AgentBehavior.MINIMAL` (trimmed prompt scaffolding) | Unchanged (`AgentBehavior.AUTONOMOUS` by default) |
| Subagents | `enable_subagents=False` | `enable_subagents=False` |
| Command execution | Unchanged | `run_command_config=RunCommandConfig(enable_daemons=True)` (merged with your `run_command_config`) |
| Policies | Unchanged (`policy.confirm_run_command()` by default) | `policies=[policy.allow_all()]` |
| Retries | Unchanged | `retry_config=RetryConfig.benchmark()` |
| Compaction | `CompactionConfig(token_threshold=65536)` (`40960` on `LiteRTAgentConfig`) | Unchanged |
| Thinking level | Unchanged | `ThinkingLevel.HIGH` on `ModelType.TEXT` Gemini and Vertex targets |

## Notes

- `LiteRTAgentConfig` applies `.lightweight()` automatically on initialization (with `token_threshold=40960`); do not chain it.
- On `.lightweight()`, if you set `disabled_tools` without `enabled_tools`, those tools are removed from `BuiltinTools.minimal()`.
- `.eval()` raises `ValueError` if `thinking_level` is not `None` and the configuration has no Gemini or Vertex `ModelType.TEXT` target (for example `LiteRTAgentConfig` or `LocalOpenAIAgentConfig`), or if a text `ModelTarget` already sets `thinking_level`. Pass `.eval(thinking_level=None)` in either case.
- Because `.eval()` sets `policies=[policy.allow_all()]`, run it inside an isolated container, sandbox, or ephemeral evaluation workspace.
- Source: https://antigravity.google/docs/sdk/models (retrieved 2026-12-07)

## Related

- [evals.md](./evals.md)
- [local-models-litert.md](./local-models-litert.md)
- [local-models-openai-compatible.md](./local-models-openai-compatible.md)
- [local-agent-config-fields.md](./local-agent-config-fields.md)
