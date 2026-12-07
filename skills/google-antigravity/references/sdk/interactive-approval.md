---
source: https://antigravity.google/docs/sdk/policies
---

# Interactive approval utilities and enforce()

`google.antigravity.utils.interactive` provides development-time terminal helpers for human-in-the-loop workflows; `google.antigravity.hooks.policy.enforce` converts a policy list into a hook for Layer 2 use.

## Signature / Usage

```python
import asyncio
from google.antigravity import LocalAgentConfig, policy
from google.antigravity.utils import interactive

config = LocalAgentConfig(
    policies=policy.safe_defaults(handler=interactive.ask_user_handler),
)

if __name__ == "__main__":
    asyncio.run(interactive.run_interactive_loop(config))
```

### Low-level `enforce()`

```python
from google.antigravity import policy
from google.antigravity.hooks.hook_runner import HookRunner
from google.antigravity.hooks.policy import enforce

policy_hook = enforce(
    [
        policy.deny_all(),
        policy.allow("view_file"),
        policy.ask_user("run_command", handler=my_approval_handler),
    ],
    # Required whenever any rule targets an MCP server ("server/*" or "server/tool"):
    mcp_servers=None,
)

hook_runner = HookRunner(hooks=[policy_hook])
```

## Options / Props

| Symbol | Description |
| --- | --- |
| `await run_interactive_loop(config, agent_class=Agent)` | Starts a terminal REPL (`exit`, `quit`, or Ctrl + C to stop) that attaches `AskQuestionHook`, sets `AgentBehavior.INTERACTIVE` (include `BuiltinTools.ASK_QUESTION` in `capabilities.enabled_tools` as well if you want the agent to call `ask_question`), upgrades unconditional `deny("run_command")` rules (including the default `confirm_run_command()`) to `ask_user("run_command", handler=ask_user_handler)`, and upgrades handler-less `policy.auto()` rules to use `ask_user_handler`. |
| `await ask_user_handler(tc: ToolCall, reason: str = "") -> bool` | Built-in `AskUserHandler` that prints the tool name, optional safety `reason`, and arguments, then prompts `Allow execution? (y/n) [n]:` using non-blocking `async_input()`. |
| `ToolConfirmationHook` | `PreToolCallDecideHook` subclass you can pass to `hooks=[ToolConfirmationHook()]` to prompt on every tool call through the hooks pipeline. |

## Notes

- Displayed tool names and arguments are sanitized for ANSI and control characters.
- `enforce()` validates at construction that every `ASK_USER` rule has a non-`None` `handler` and that `mcp_servers` is supplied whenever MCP-scoped rules are present, raising `ValueError` otherwise. Include `policy.deny_all()` when using `enforce()` as an allowlist: standalone `enforce()` allows unmatched calls, ignores `policy.auto()` rules, and does not enforce native `workspace_only()` path checks. Use it when building directly on Layer 2 (`Conversation` and `HookRunner`) instead of `Agent`.
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [policy-auto.md](./policy-auto.md)
- [human-in-the-loop.md](./human-in-the-loop.md)
- [hooks.md](./hooks.md)
