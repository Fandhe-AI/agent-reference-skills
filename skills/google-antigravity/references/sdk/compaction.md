---
source: https://antigravity.google/docs/sdk/sessions
---

# Context compaction (CompactionConfig)

Long multi-turn and tool-heavy sessions accumulate large trajectories. `CompactionConfig(token_threshold: int | None = None)` summarizes older turns once active context exceeds `token_threshold`.

## Signature / Usage

```python
@hooks.on_compaction
async def on_compacted(step: types.Step) -> None:
    print(f"Context compacted at trajectory step {step.step_index}")


config = LocalAgentConfig(
    compaction_config=CompactionConfig(token_threshold=50_000),
    hooks=[on_compacted],
)

async with Agent(config) as agent:
    response = await agent.chat(
        "Inspect each package directory and compile an architecture overview."
    )
    print(await response.text())

    # History indices of completed compaction steps (filter out subagent steps if any)
    for idx in agent.conversation.compaction_indices:
        compaction_step = agent.conversation.history[idx]
        if not compaction_step.parent_trajectory_id:
            print(
                f"History[{idx}]: {compaction_step.type.value} ({compaction_step.status.value})"
            )
```

## Options / Props

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `token_threshold` | `int \| None` | `None` | Must be `> 0`. When `None`, the runtime applies its built-in default threshold. |

## Notes

- Set via `LocalAgentConfig(compaction_config=...)`. Recent turns are kept verbatim.
- `.lightweight()` sets `CompactionConfig(token_threshold=65536)` unless you supply an explicit `compaction_config`. `LiteRTAgentConfig` derives `CompactionConfig(token_threshold=40960)` from its 65,536-token KV cache (reserving 16,384 output tokens and an 8,192-token safety buffer) unless overridden.
- `CapabilitiesConfig.compaction_threshold` is deprecated and emits a deprecation warning; pass `compaction_config` directly.
- Observe compactions in real time with `@hooks.on_compaction` (receives the compaction `types.Step`) or afterward via `agent.conversation.compaction_indices`. Compacted steps remain in `agent.conversation.history` for auditing even after they leave the model's active prompt window.
- Sample: `compaction.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/sessions (retrieved 2026-12-07)

## Related

- [hooks.md](./hooks.md)
- [config-presets.md](./config-presets.md)
- [local-models-litert.md](./local-models-litert.md)
