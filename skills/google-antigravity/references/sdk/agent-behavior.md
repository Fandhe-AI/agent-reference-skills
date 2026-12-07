---
source: https://antigravity.google/docs/sdk/personas
---

# AgentBehavior and slash commands

Tune how the runtime frames planning, autonomy, and prompt size with `AgentBehavior`, and trigger built-in harness commands such as `/plan` with `types.SlashCommand`.

## Signature / Usage

```python
from google.antigravity import (
    AgentBehavior,
    CapabilitiesConfig,
    LocalAgentConfig,
)

config = LocalAgentConfig(
    capabilities=CapabilitiesConfig(
        agent_behavior=AgentBehavior.INTERACTIVE,
    ),
)
```

### Programmatic `/plan`

```python
with tempfile.TemporaryDirectory() as tmpdir:
    config = LocalAgentConfig(
        workspaces=[tmpdir],
        app_data_dir=tmpdir,
        policies=[policy.allow_all()],
        capabilities=CapabilitiesConfig(
            agent_behavior=AgentBehavior.INTERACTIVE,
        ),
    )

    async with Agent(config) as agent:
        prompt = [
            types.SlashCommand(name=types.BuiltinSlashCommandName.PLAN),
            "Build a CLI utility that validates CSV files against a schema.",
        ]
        response = await agent.chat(prompt)
        print(await response.text())

        # Inspect generated Markdown plan artifacts in app_data_dir
        for plan_path in pathlib.Path(tmpdir).rglob("*.md"):
            print(f"Generated plan artifact: {plan_path}")
```

## Options / Props

| Enum member | Value | Default | Behavior |
| --- | --- | --- | --- |
| `AgentBehavior.AUTONOMOUS` | `"autonomous"` | Yes | Non-interactive execution. Directs the agent to resolve tasks end to end without waiting for human input. |
| `AgentBehavior.INTERACTIVE` | `"interactive"` | No | Collaborative execution. Directs the agent to surface plans, check assumptions, and work with a user across turns; enables planning mode and built-in slash commands. |
| `AgentBehavior.MINIMAL` | `"minimal"` | No | Compact prompt profile for small-context and on-device models. Filters default instructions down to core identity, guidelines, and communication style. |

## Notes

- Set on `CapabilitiesConfig(agent_behavior=...)` or `types.SubagentCapabilities(agent_behavior=...)` for a static subagent. `.lightweight()` sets `AgentBehavior.MINIMAL`; `LiteRTAgentConfig` applies it automatically.
- `types.BuiltinSlashCommandName.PLAN` (`"plan"`) instructs the agent to inspect the task, produce a structured Markdown implementation plan artifact under `app_data_dir`, and pause for review. `types.SlashCommand(name: BuiltinSlashCommandName)` is an immutable `Content` primitive placed in a prompt list alongside text or media. Both are exported from `google.antigravity.types`.
- Pair `/plan` with `AgentBehavior.INTERACTIVE` and a policy that permits file operations so the agent can write the plan artifact into `app_data_dir` (must be an absolute path). Runnable sample: `slash_commands.py`.
- Antigravity SDK slash commands are harness commands for this SDK, not Claude Code slash commands or custom commands (anthropic-claude-code-extend skill).
- Source: https://antigravity.google/docs/sdk/personas (retrieved 2026-12-07)

## Related

- [system-instructions.md](https://antigravity.google/docs/sdk/personas)
- [human-in-the-loop.md](https://antigravity.google/docs/sdk/personas)
- [app-data-dir.md](./app-data-dir.md)
