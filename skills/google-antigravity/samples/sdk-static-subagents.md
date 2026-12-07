---
source: https://antigravity.google/docs/sdk/subagents
---

# SDK Static Specialist Subagents

Define purpose-built subagents with `types.SubagentConfig` and delegate to them by name.

## Signature / Usage

```python
from google.antigravity import (
    Agent,
    BuiltinTools,
    LocalAgentConfig,
    types,
)

security_reviewer = types.SubagentConfig(
    name="security_reviewer",
    description="Audits Python files for injection, auth, and secret-handling bugs.",
    system_instructions=(
        "Inspect the requested files and report concrete vulnerabilities "
        "with file paths, line numbers, and remediation steps."
    ),
    capabilities=types.SubagentCapabilities(
        enabled_tools=[BuiltinTools.VIEW_FILE],
    ),
)

test_writer = types.SubagentConfig(
    name="test_writer",
    description="Creates and updates pytest unit tests for specified modules.",
    system_instructions="Write focused pytest tests covering edge cases.",
    capabilities=types.SubagentCapabilities(
        enabled_tools=BuiltinTools.file_tools(),
    ),
)

config = LocalAgentConfig(
    workspaces=["./project"],
    subagents=[security_reviewer, test_writer],
)

async with Agent(config) as agent:
    response = await agent.chat(
        "Ask security_reviewer to audit src/auth.py, then have test_writer add regression tests."
    )
    print(await response.text())
```

## Notes

- Omitting `capabilities` gives a subagent only `BuiltinTools.read_only()`; an empty `SubagentCapabilities()` enables `BuiltinTools.default()`.
- Subagent delegation is on by default (`enable_subagents=True`); the root agent can also spawn a `"self"` clone.
- Root policies also enforce every tool call made inside subagents.
- These are Antigravity SDK subagents, not Claude Code subagents, Codex subagents, or OpenCode agents (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).
- Source: https://antigravity.google/docs/sdk/subagents (retrieved 2026-12-07)

## Related

- [Static subagents](../references/sdk/static-subagents.md)
- [Dynamic subagents](../references/sdk/dynamic-subagents.md)
- [Subagent skills](../references/sdk/subagent-skills.md)
