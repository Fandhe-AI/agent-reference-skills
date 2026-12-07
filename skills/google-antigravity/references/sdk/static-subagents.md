---
source: https://antigravity.google/docs/sdk/subagents
---

# Static specialist subagents (SubagentConfig)

Define purpose-built subagents with `types.SubagentConfig` and pass them to `LocalAgentConfig(subagents=[...])`. Each specialist can define its own instructions, built-in capabilities, custom Python tools, model name, and skill visibility.

## Signature / Usage

```python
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
```

### Scoped tools and model override

```python
compliance_checker = types.SubagentConfig(
    name="compliance_checker",
    description="Checks source files against compliance rules.",
    model="gemini-4-hydrogen",
    # Only compliance_checker sees query_compliance_rules;
    # it cannot see or call publish_release_tag.
    tools=[query_compliance_rules],
    capabilities=types.SubagentCapabilities(
        enabled_tools=[BuiltinTools.VIEW_FILE],
    ),
)

config = LocalAgentConfig(
    tools=[publish_release_tag],
    subagents=[compliance_checker],
)
```

## Options / Props

### `types.SubagentConfig`

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | `str` | Required | Unique identifier used by `invoke_subagent`, `allowed_subagents`, and `workflows.agent(type_name=...)` (do not use `"self"`, which is reserved for the built-in dynamic clone subagent). |
| `description` | `str` | Required | Concise description telling the delegating agent when to invoke this subagent. |
| `system_instructions` | `str \| SystemInstructions \| None` | `None` | Optional subagent instructions (`None` inherits the root agent's `system_instructions`). Plain `str` and `TemplatedSystemInstructions` append to (or override the identity of) default subagent instructions; `CustomSystemInstructions` replaces the default `<identity>` section while retaining remaining built-in subagent runtime sections. |
| `capabilities` | `SubagentCapabilities \| None` | `None` | Built-in tool, behavior, delegation, and shell settings. When `None`, defaults to `BuiltinTools.read_only()`. |
| `tools` | `list[Callable[..., Any] \| str] \| None` | `[]` | Custom Python tool callables or registered tool names exposed to this subagent. |
| `model` | `str \| None` | `None` | Optional model name override (for example, `"gemini-4-hydrogen"`). Always executes against the parent agent's configured endpoint. |
| `skills_config` | `SubagentSkillsConfig \| SubagentInheritSkillsConfig \| SubagentNoneSkillsConfig \| SubagentOverrideSkillsConfig \| None` | `None` | Controls how the subagent inherits, overrides, or disables skills. When `None`, inherits all parent skills. |

### `types.SubagentCapabilities`

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `agent_behavior` | `AgentBehavior` | `AgentBehavior.AUTONOMOUS` | Execution mode for the subagent (`AUTONOMOUS`, `INTERACTIVE`, or `MINIMAL`). |
| `allowed_subagents` | `list[str] \| None` | `None` | Allowlist of declared subagent names this subagent may invoke when nested delegation is enabled (an empty list `[]` behaves like `None` and permits all declared subagents; omit `INVOKE_SUBAGENT` to block delegation). Cannot be set when `INVOKE_SUBAGENT` and `RUN_WORKFLOW` are disabled or omitted from `enabled_tools`. |
| `enabled_tools` | `list[BuiltinTools] \| None` | `None` | Explicit allowlist of built-in tools. Mutually exclusive with `disabled_tools`. Pass `[]` (or `BuiltinTools.none()`) to disable all built-in tools. |
| `disabled_tools` | `list[BuiltinTools] \| None` | `None` | Explicit denylist subtracted from `BuiltinTools.default()`. Mutually exclusive with `enabled_tools`. |
| `run_command_config` | `RunCommandConfig \| None` | `None` | Optional per-subagent `run_command` configuration. On local agent configs, overrides per-subagent `timeout_seconds` (when `run_command` is enabled), while `enable_daemons` and `enable_sandbox` are inherited from the root agent. |

## Notes

- When `SubagentConfig.capabilities` is `None`, the subagent receives only `BuiltinTools.read_only()` (`view_file`, `read_url_content`, `schedule`, `finish`); passing an empty `types.SubagentCapabilities()` enables `BuiltinTools.default()`. Specify `enabled_tools` explicitly to keep each specialist's tool boundary predictable.
- Custom tools passed to `SubagentConfig(tools=[...])` are registered with the session's `ToolRunner` and exposed only to that subagent unless also in the root `tools`. Root-only tools are hidden from static subagents unless listed (as the callable or its string name). Root `mcp_servers` are inherited by dynamic `"self"` subagents, while static specialists are isolated from root MCP servers.
- `SubagentConfig.model` accepts a model name string (not a `ModelTarget`) and always uses the parent agent's endpoint and credentials.
- These are Antigravity SDK subagents, distinct from Claude Code subagents (anthropic-claude-code-extend) and Codex subagents (openai-codex).
- Sample: `subagents.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/subagents (retrieved 2026-12-07)

## Related

- [subagent-skills.md](./subagent-skills.md)
- [subagent-hierarchies.md](./subagent-hierarchies.md)
- [system-instructions.md](./system-instructions.md)
