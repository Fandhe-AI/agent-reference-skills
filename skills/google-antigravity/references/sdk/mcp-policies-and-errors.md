---
source: https://antigravity.google/docs/sdk/mcp
---

# MCP safety policies and error handling

Enforce declarative policies on MCP tools and handle MCP failures with hooks.

## Signature / Usage

```python
async def confirm_mutation(call: types.ToolCall) -> bool:
    answer = await asyncio.to_thread(
        input,
        f"Allow {call.server_name}/{call.name} with {call.args}? [y/N]: ",
    )
    return answer.strip().lower() == "y"


db_server = types.McpStdioServer(
    name="billing_db",
    command="python3",
    args=["billing_mcp.py"],
    # Eagerly load schemas since policy.deny_all() blocks view_file
    force_all_tools_eager=True,
)

config = LocalAgentConfig(
    mcp_servers=[db_server],
    policies=[
        policy.deny_all(),
        # Allow all tools on billing_db unless a more specific rule matches
        policy.allow(db_server),
        # Require confirmation for write queries
        policy.ask_user(
            db_server,
            ["update_invoice", "issue_refund"],
            handler=confirm_mutation,
        ),
        # Unconditionally block schema changes (specific deny beats server allow)
        policy.deny(
            db_server,
            ["drop_table"],
            reason="Schema deletion is blocked in this environment.",
        ),
    ],
)
```

### Error hook

```python
@hooks.on_tool_error
async def handle_mcp_error(err: Exception) -> str | None:
    if isinstance(err, ToolExecutionError) and err.server_name:
        return (
            f"MCP tool '{err.server_name}/{err.tool_name}' failed: {err}. "
            "Continue with cached data or report the outage to the user."
        )
    return None
```

## Notes

- `LocalAgentConfig` defaults to `policy.confirm_run_command()`, which gates `run_command` and permits MCP tool calls. For production agents pass explicit declarative policies from `google.antigravity.policy` (or `google.antigravity.hooks.policy`).
- `policy.allow()`, `policy.deny()`, and `policy.ask_user()` accept any `McpStdioServer` or `McpStreamableHttpServer` object plus an optional `mcp_tools` sequence of tool names (`list[str]`, not a bare `str`). Omitting `mcp_tools` creates a server-wide wildcard rule (`"<server>/*"`); `mcp_tools=["tool_a", "tool_b"]` creates per-tool rules (`"<server>/tool_a"`, `"<server>/tool_b"`) that take precedence over server-wide and global wildcards. `when=` predicates (inspecting `args: dict`, a Pydantic model, or `types.ToolCall` where `call.server_name` identifies the server) and `reason=` on `deny` / `ask_user` are supported.
- Caution: whenever `mcp_servers` is non-empty, the `Agent` startup guard rejects an explicitly empty `policies=[]` with `ValueError` unless you also register a `PreToolCallDecideHook`. Keep a policy list such as `[policy.deny_all(), policy.allow(server, [...])]` or `[policy.allow_all()]`.
- Runtime tool errors invoke any registered `@hooks.on_tool_error` hook with a `ToolExecutionError` whose `.tool_name` is the MCP tool name and `.server_name` matches the configured server `name`; a non-empty returned string replaces the error text sent to the model, `None` keeps the default.
- In `@hooks.pre_tool_call_decide` and `@hooks.post_tool_call`, inspect `call.server_name` and `result.server_name` to tell MCP invocations from built-in and custom tools (`server_name` is `None` for non-MCP tools).
- Unreachable HTTP endpoints, bad commands, or slow initialization fail fast on the first turn as `AntigravityExecutionError`; set `timeout_seconds` to lower the default `300`-second startup and tool-listing timeout.
- Sample: `mcp_tools.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/mcp (retrieved 2026-12-07)

## Related

- [mcp-servers.md](./mcp-servers.md)
- [policy-precedence.md](./policy-precedence.md)
- [hook-patterns.md](./hook-patterns.md)
