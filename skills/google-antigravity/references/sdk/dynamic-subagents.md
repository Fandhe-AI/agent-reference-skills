---
source: https://antigravity.google/docs/sdk/subagents
---

# Dynamic self-delegation subagents

Subagent delegation is enabled by default on `LocalAgentConfig`: `CapabilitiesConfig.enable_subagents` defaults to `True`, and `BuiltinTools.INVOKE_SUBAGENT` (wire name `invoke_subagent`) is in `BuiltinTools.default()`. Without registering any `SubagentConfig`, the root agent can spawn a `"self"` subagent that clones its instructions and tool access.

## Signature / Usage

```python
from google.antigravity import Agent, LocalAgentConfig

# enable_subagents=True and BuiltinTools.INVOKE_SUBAGENT are active by default
config = LocalAgentConfig(workspaces=["./repo"])

async with Agent(config) as agent:
    response = await agent.chat(
        "Use a subagent to inspect all packages under src/ and summarize their dependencies."
    )
    print(await response.text())
```

### Disable subagent delegation

```python
# Turn off all subagent and workflow spawning
no_subagents = LocalAgentConfig(
    capabilities=CapabilitiesConfig(enable_subagents=False),
)

# Disable ad-hoc invoke_subagent calls while keeping run_workflow available
workflows_only = LocalAgentConfig(
    capabilities=CapabilitiesConfig(
        disabled_tools=[BuiltinTools.INVOKE_SUBAGENT],
    ),
)
```

## Notes

- Subagents here are Antigravity SDK child agents (`invoke_subagent`), distinct from Claude Code subagents (anthropic-claude-code-extend), Codex subagents (openai-codex), and OpenCode agents (opencode-usage).
- `BuiltinTools.START_SUBAGENT` (`"start_subagent"`) is a deprecated alias that resolves to `BuiltinTools.INVOKE_SUBAGENT`; use the latter in new configurations, policies, and hooks.
- `enable_subagents=False` turns off both `invoke_subagent` and `run_workflow` (`.lightweight()` and `.eval()` set it too). To disable only `invoke_subagent`, pass `disabled_tools=[BuiltinTools.INVOKE_SUBAGENT]`.
- Sample: `subagents.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/subagents (retrieved 2026-12-07)

## Related

- [static-subagents.md](./static-subagents.md)
- [subagent-hierarchies.md](./subagent-hierarchies.md)
- [workflows-authoring.md](https://antigravity.google/docs/sdk/workflows)
