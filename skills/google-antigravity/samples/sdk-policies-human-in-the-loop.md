---
source: https://antigravity.google/docs/sdk/policies
---

# SDK Policies and Human-in-the-Loop Approval

Allowlist tools with `policy.deny_all()` plus `allow()` rules, gate shell commands with `ask_user()`, and run commands under the OS sandbox.

## Signature / Usage

Allowlist with a confirmation handler for `run_command`:

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig, policy, types


def approve_shell(tool_call: types.ToolCall, reason: str = "") -> bool:
    print(f"Confirm {tool_call.name}: {tool_call.args} ({reason})")
    return False


async def main() -> None:
    config = LocalAgentConfig(
        policies=[
            policy.deny_all(),
            policy.allow(types.BuiltinTools.VIEW_FILE.value),
            policy.allow(types.BuiltinTools.SEARCH_WEB.value),
            policy.ask_user(
                types.BuiltinTools.RUN_COMMAND.value,
                handler=approve_shell,
                name="confirm-shell",
                reason="Shell commands require explicit review.",
            ),
        ],
    )
    async with Agent(config) as agent:
        response = await agent.chat("Inspect the README in this directory.")
        print(await response.text())


if __name__ == "__main__":
    asyncio.run(main())
```

Sandboxed autonomous execution that blocks `BypassSandbox`:

```python
import asyncio
from google.antigravity import (
    Agent,
    CapabilitiesConfig,
    LocalAgentConfig,
    policy,
    types,
)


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


if __name__ == "__main__":
    asyncio.run(main())
```

## Notes

- Default `policies` is `policy.confirm_run_command()`: shell commands are denied until you allow or confirm them.
- Passing `policy.allow_all()` alone also disables workspace path containment; pair it with `policy.workspace_only(workspaces)`.
- If a `when` predicate or handler raises, evaluation fails closed (the call is denied).
- These SDK policies are separate from the permissions of Claude Code, OpenAI Codex, and OpenCode (see the anthropic-claude-code-admin, openai-codex, and opencode-usage skills).
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [Policy builders](../references/sdk/policy-builders.md)
- [Policy presets](../references/sdk/policy-presets.md)
- [Policy precedence](../references/sdk/policy-precedence.md)
- [Interactive approval](../references/sdk/interactive-approval.md)
