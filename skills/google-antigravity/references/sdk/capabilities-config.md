---
source: https://antigravity.google/docs/sdk/tools
---

# CapabilitiesConfig: shell execution, output truncation, ask_question

Configure how `run_command` executes (`RunCommandConfig`), cap tool output size (`ToolOutputTruncationConfig`), and opt in to interactive questions through `CapabilitiesConfig`.

## Signature / Usage

```python
from google.antigravity import (
    CapabilitiesConfig,
    LocalAgentConfig,
    policy,
    types,
)

config = LocalAgentConfig(
    workspaces=["./project"],
    capabilities=CapabilitiesConfig(
        run_command_config=types.RunCommandConfig(
            enable_daemons=False,
            timeout_seconds=120.0,
            enable_sandbox=True,
        ),
    ),
    policies=[
        policy.workspace_only(["./project"]),
        policy.deny(
            types.BuiltinTools.RUN_COMMAND.value,
            when=lambda args: bool(args.get("BypassSandbox")),
            name="block-sandbox-bypass",
            reason="Unsandboxed command execution is disabled.",
        ),
        policy.allow_all(),
    ],
)
```

### Truncate large tool outputs

```python
config = LocalAgentConfig(
    capabilities=CapabilitiesConfig(
        tool_output_truncation_config=ToolOutputTruncationConfig(
            max_tokens=8_000
        ),
    ),
)
```

### Opt in to ASK_QUESTION

```python
config = LocalAgentConfig(
    hooks=[interactive.AskQuestionHook()],
    capabilities=CapabilitiesConfig(
        agent_behavior=AgentBehavior.INTERACTIVE,
        enabled_tools=[*BuiltinTools.default(), BuiltinTools.ASK_QUESTION],
    ),
)
```

## Options / Props

### `RunCommandConfig`

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `enable_daemons` | `bool` | `False` | Exposes `IsDaemon` on `run_command` so the agent can start background processes (such as dev servers or watchers) without blocking turn completion. |
| `timeout_seconds` | `float \| None` | `None` | Maximum command runtime in seconds (`> 0`). When `None`, the runtime applies a 600-second (10-minute) default timeout. |
| `enable_sandbox` | `bool` | `False` | Runs shell commands inside the OS-level sandbox when supported on the host, reporting availability on `agent.sandbox_status`. |

## Notes

- `BuiltinTools.RUN_COMMAND` is in `BuiltinTools.default()`, but `LocalAgentConfig` defaults to `policies=policy.confirm_run_command()`, which rejects shell commands until you explicitly allow or confirm them.
- `ToolOutputTruncationConfig(max_tokens=...)` (or a non-negative `int` passed directly to `tool_output_truncation_config`) caps the estimated token size of individual tool responses: the runtime preserves the leading prefix, drops the tail, and appends a truncation notice. `max_tokens=0` disables truncation.
- Large MCP tool responses spill to disk under `mcp_max_output_bytes` (see [mcp-servers.md](https://antigravity.google/docs/sdk/mcp)).
- `ASK_QUESTION` is excluded from `BuiltinTools.default()` so headless agents do not pause for input. Enable it by including it in `enabled_tools`, setting `agent_behavior=AgentBehavior.INTERACTIVE` (without `INTERACTIVE` it logs a warning), and registering `interactive.AskQuestionHook()` or a custom `@hooks.on_interaction` handler.
- Sample: `autonomous_shell.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/tools (retrieved 2026-12-07)

## Related

- [command-sandboxing.md](https://antigravity.google/docs/sdk/policies)
- [human-in-the-loop.md](https://antigravity.google/docs/sdk/personas)
- [reference-types.md](https://antigravity.google/docs/sdk/reference)
