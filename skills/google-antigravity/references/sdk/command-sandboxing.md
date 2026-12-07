---
source: https://antigravity.google/docs/sdk/policies
---

# OS-level command sandboxing (RunCommandConfig)

Policies decide whether `run_command` may execute; OS-level sandboxing confines what an approved shell command can access on the host filesystem and system interfaces.

## Signature / Usage

```python
async def main() -> None:
    workspaces = ["/abs/path/to/project"]
    config = LocalAgentConfig(
        workspaces=workspaces,
        capabilities=CapabilitiesConfig(
            run_command_config=types.RunCommandConfig(
                enable_sandbox=True,
                timeout_seconds=120,
                enable_daemons=False,
            ),
        ),
        # Permit sandboxed commands while blocking BypassSandbox and confining paths
        policies=[
            policy.workspace_only(workspaces),
            policy.deny(
                types.BuiltinTools.RUN_COMMAND.value,
                when=lambda args: bool(args.get("BypassSandbox")),
                name="block-sandbox-bypass",
                reason="Unsandboxed command execution is disabled.",
            ),
            policy.allow_all(),
        ],
    )

    async with Agent(config) as agent:
        status = agent.sandbox_status
        if status is not None and not status.available:
            raise RuntimeError(
                f"OS sandbox unavailable: {status.unavailable_reason}"
            )

        response = await agent.chat("Run pytest and summarize any failures.")
        print(await response.text())
```

## Options / Props

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `enable_sandbox` | `bool` | `False` | Executes `run_command` calls inside the OS-level command sandbox when supported by the host environment. |
| `enable_daemons` | `bool` | `False` | Exposes `IsDaemon=True` on `run_command` so the agent can start background servers or watchers that outlive a single command call. |
| `timeout_seconds` | `float \| None` | `None` | Maximum command runtime in seconds (`> 0`). When `None`, uses the runtime default of `600` seconds (10 minutes). |

## Notes

- Configure via `types.RunCommandConfig` on `CapabilitiesConfig.run_command_config`. Subagents inherit `enable_sandbox` and `enable_daemons` from the root agent, while `SubagentCapabilities.run_command_config` can override per-subagent `timeout_seconds`.
- Inspect `agent.sandbox_status` (also `agent.conversation.sandbox_status`) after entering the session. It returns `None` before the session starts or if the backend does not report status. When host preflight detects that OS-level sandboxing cannot be enforced (for example Linux without unprivileged user namespaces, or Windows builds without process security environments), the SDK logs a startup warning and sets `SandboxStatus(available=False, unavailable_reason="...")`. On Linux, macOS, and Windows backends, initialization failures (including restricted containers where preflight reports `available=True` but namespace or mount syscalls are blocked) fail the `run_command` call rather than silently executing unsandboxed. Platforms with a no-op sandbox backend run `run_command` without OS sandboxing.
- Enabling `enable_sandbox=True` exposes an optional `BypassSandbox` parameter on `run_command`; add an explicit `policy.deny()` (or `policy.ask_user()`) rule for it whenever you pair sandboxing with `policy.allow_all()`. In untrusted environments combine sandboxing with explicit `deny()`, `ask_user()`, or `auto()` rules rather than relying on `allow_all()` alone.
- This is the Antigravity SDK's own `run_command` sandbox, distinct from Claude Code sandboxing (anthropic-claude-code-admin) and the Codex sandbox (openai-codex).
- Sample: `sandboxing.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [capabilities-config.md](./capabilities-config.md)
- [policy-presets.md](./policy-presets.md)
- [evals.md](./evals.md)
