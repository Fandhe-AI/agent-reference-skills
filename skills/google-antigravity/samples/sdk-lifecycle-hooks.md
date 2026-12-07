---
source: https://antigravity.google/docs/sdk/lifecycle
---

# SDK Lifecycle Hooks

Gate and rewrite tool calls with `@hooks.pre_tool_call_decide`, and force a verification pass with `@hooks.stop`.

## Signature / Usage

```python
import os
from google.antigravity import Agent, LocalAgentConfig, hooks, policy, types


@hooks.pre_tool_call_decide
def block_env_files(call: types.ToolCall) -> types.HookResult:
    raw_path = (
        call.canonical_path
        or call.args.get("AbsolutePath")
        or call.args.get("Path")
    )
    target = os.path.normpath(str(raw_path)) if raw_path else ""
    if os.path.basename(target) == ".env" or target.endswith(".env"):
        return types.HookResult(
            allow=False,
            message="Reading or modifying .env files is prohibited.",
        )
    return types.HookResult(allow=True)


@hooks.pre_tool_call_decide
async def clamp_search_limit(call: types.ToolCall) -> types.HookResult:
    if call.name == "search_logs" and call.args.get("limit", 0) > 50:
        # Shallow-merges into call.args; other keys (like "query") stay intact
        return types.HookResult(allow=True, modified_args={"limit": 50})
    return types.HookResult(allow=True)


def search_logs(query: str, limit: int = 20) -> str:
    """Searches recent service logs."""
    return f"Returned {limit} log entries matching {query!r}."


config = LocalAgentConfig(
    tools=[search_logs],
    hooks=[block_env_files, clamp_search_limit],
    policies=[policy.confirm_run_command()],
)
```

Continue at idle with `@hooks.stop`:

```python
from google.antigravity import LocalAgentConfig, hooks, types


@hooks.stop
async def require_verification(args: types.StopArgs) -> types.StopHookResult:
    if (
        args.continuation_count == 0
        and args.stop_reason == types.StopReason.UNSPECIFIED
        and not args.error_message
        and "Verification:" not in args.response_text
    ):
        return types.StopHookResult(
            decision=types.StopDecision.CONTINUE,
            reason="Add a concise 'Verification:' section listing the checks you ran.",
        )
    return types.StopHookResult(decision=types.StopDecision.ALLOW_STOP)


config = LocalAgentConfig(hooks=[require_verification])
```

## Notes

- Pre-tool hooks run in registration order before declarative `policies`; the first `allow=False` short-circuits, and `allow=True` does not override a policy denial.
- Always check `args.continuation_count` and `args.stop_reason` in stop hooks so verification loops terminate.
- These are Python SDK hooks; the `hooks.json` shell-command hooks of the App and CLI are a separate mechanism (see the hooks.json sample). Both differ from Claude Code, Gemini CLI, and OpenAI Codex hooks (see the anthropic-claude-code-extend, google-gemini-cli, and openai-codex skills).
- SDK policy tool names use `view_file`; `hooks.json` matchers use `read_file`.
- Source: https://antigravity.google/docs/sdk/lifecycle (retrieved 2026-12-07)

## Related

- [SDK hooks](../references/sdk/hooks.md)
- [Hook patterns](../references/sdk/hook-patterns.md)
- [Hook context](../references/sdk/hook-context.md)
