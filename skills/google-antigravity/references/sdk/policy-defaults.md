---
source: https://antigravity.google/docs/sdk/policies
---

# Default security posture and policy imports

`LocalAgentConfig`, `LiteRTAgentConfig`, and `LocalOpenAIAgentConfig` ship with conservative defaults.

## Signature / Usage

```python
from google.antigravity import policy
```

```python
from google.antigravity.hooks.policy import (
    AskUserHandler,
    Predicate,
    enforce,
    flatten_policies,
)
```

## Options / Props

### Removing tools vs. denying calls

| Mechanism | Layer | Visible to model | Best for |
| --- | --- | --- | --- |
| `CapabilitiesConfig.enabled_tools` / `disabled_tools` | Session configuration | No (removed from prompt) | Tools the agent never needs, saving context tokens and preventing attempted calls. |
| `policy.deny()` / `policy.ask_user()` | Runtime hook evaluation | Yes (rejected or gated per call) | Conditional checks on arguments, interactive confirmation, or returning targeted denial reasons. |

## Notes

- Shell commands are denied by default: `policies` defaults to `policy.confirm_run_command()`, which blocks `run_command` and approves all other enabled tools (file reads and edits, web tools, custom Python tools, MCP tools, subagents).
- Workspace path containment is active: file and directory tools, `run_command` working directories, and `run_workflow` script paths are scoped to `workspaces` (default `[os.getcwd()]`, plus `app_data_dir`, configured `skills_paths`, and the OS temporary directory) with `..` and symlink resolution; sensitive in-workspace files (such as `.env` files and writes into `.git`) require confirmation (automatically denied under the default `confirm_run_command()` when no approval handler is provided). For `@hooks.pre_tool_call_decide` hooks and recorded `Step.tool_calls`, `ToolCall.canonical_path` also collapses `.` and `..` segments.
- Startup safety guard: if write tools or MCP servers are active and you pass an empty `policies=[]` without a `PreToolCallDecideHook`, entering `async with Agent(config)` raises `ValueError`.
- Subagent inheritance: the source says root policies also enforce every tool call inside subagent and workflow trajectories. Source inconsistency: the Workflows page states that "Direct `call_tool()` steps bypass declarative `policies` and tool lifecycle hooks, whereas `run_workflow` itself and every tool invoked by spawned `workflows.agent(...)` agents enforce your policies and hooks." Inside a workflow, policies therefore cover `run_workflow` and tools called by spawned `workflows.agent(...)` agents, not direct `workflows.call_tool()` steps (see [Workflow primitives](./workflow-primitives.md)).
- `google.antigravity.policy` exports `allow`, `allow_all`, `ask_user`, `auto`, `AutoPolicy`, `confirm_run_command`, `Decision`, `deny`, `deny_all`, `Policy`, `safe_defaults`, and `workspace_only`. Low-level hook wiring and type aliases (`enforce`, `flatten_policies`, `Predicate`, `AskUserHandler`) come from `google.antigravity.hooks.policy`. Single `Policy` instances or nested lists can be passed to `LocalAgentConfig(policies=[...])`; nested sequences are flattened.
- These are Antigravity SDK tool-execution policies, distinct from Claude Code permissions (anthropic-claude-code-admin), Codex approvals and sandbox (openai-codex), and OpenCode permissions (opencode-usage).
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [policy-builders.md](./policy-builders.md)
- [policy-presets.md](./policy-presets.md)
- [policy-precedence.md](./policy-precedence.md)
