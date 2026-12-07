---
source: https://antigravity.google/docs/sdk/mcp
---

# MCP servers (McpStdioServer and McpStreamableHttpServer)

Connect external Model Context Protocol servers by passing `types.McpStdioServer` or `types.McpStreamableHttpServer` entries to `mcp_servers=[...]` on `LocalAgentConfig` (or `LiteRTAgentConfig` / `LocalOpenAIAgentConfig`).

## Signature / Usage

```python
import asyncio
import os
from google.antigravity import Agent, LocalAgentConfig, types

sqlite_server = types.McpStdioServer(
    name="sqlite_explorer",
    command="npx",
    args=["-y", "@example/sqlite-mcp-server"],
    env={"SQLITE_DB_PATH": os.path.abspath("./data/app.db")},
    timeout_seconds=30,
)

config = LocalAgentConfig(mcp_servers=[sqlite_server])


async def main() -> None:
    async with Agent(config) as agent:
        response = await agent.chat(
            "List the tables in the database and count active users."
        )
        print(await response.text())


if __name__ == "__main__":
    asyncio.run(main())
```

### Remote Streamable HTTP server

```python
issue_tracker = types.McpStreamableHttpServer(
    name="issue-tracker",
    url="https://mcp.example.com/mcp",
    headers={
        "Authorization": f"Bearer {os.environ['ISSUE_TRACKER_TOKEN']}",
        "X-Client-Env": "production",
    },
    timeout_seconds=20,
)

config = LocalAgentConfig(mcp_servers=[issue_tracker])
```

### Allowlist or denylist server tools

```python
# Expose only read operations from a broad repository server
repo_reader = types.McpStreamableHttpServer(
    name="repo_mcp",
    url="https://repo-mcp.example.com/mcp",
    enabled_tools=["get_file", "search_code", "list_commits"],
)

# Expose all tools except destructive operations on a local server
db_server = types.McpStdioServer(
    name="analytics_db",
    command="python3",
    args=["analytics_mcp.py"],
    disabled_tools=["drop_table", "truncate_table"],
)
```

### Eager loading

```python
fast_lookup = types.McpStreamableHttpServer(
    name="feature_flags",
    url="https://flags.example.com/mcp",
    enabled_tools=["get_flag", "list_flags"],
    force_all_tools_eager=True,
)
```

### Large output spillover

```python
config = LocalAgentConfig(
    mcp_servers=[
        types.McpStreamableHttpServer(
            name="docs_index",
            url="https://docs-mcp.example.com/mcp",
            force_all_tools_eager=True,
        )
    ],
    capabilities=CapabilitiesConfig(
        mcp_max_output_bytes=65_536,  # Inline MCP outputs up to 64 KiB
    ),
)
```

## Options / Props

### `types.McpStdioServer`

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | `str` | Required | Unique server identifier matching `^[a-zA-Z0-9_-]+$`. |
| `command` | `str` | Required | Executable path or command name used to launch the subprocess. |
| `args` | `list[str]` | `[]` | Command-line arguments passed to `command`. |
| `env` | `dict[str, str] \| None` | `None` | Environment variables merged into the spawned subprocess environment. |
| `type` | `Literal["stdio"]` | `"stdio"` | Transport discriminator (fixed to `"stdio"`). |
| `timeout_seconds` | `int \| None` | `None` | Optional timeout in seconds for connecting to the server and listing its tools (defaults to `300` seconds when `None`). |
| `enabled_tools` | `list[str] \| None` | `None` | Explicit allowlist of tool names to expose from this server. Mutually exclusive with `disabled_tools`. |
| `disabled_tools` | `list[str] \| None` | `None` | Explicit denylist of tool names to hide from this server. Mutually exclusive with `enabled_tools`. |
| `force_all_tools_eager` | `bool` | `False` | When `True`, loads all active tool declarations from this server eagerly into the model prompt instead of writing per-tool schemas for on-demand loading. |

### `types.McpStreamableHttpServer`

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | `str` | Required | Unique server identifier matching `^[a-zA-Z0-9_-]+$`. |
| `url` | `str` | Required | Streamable HTTP endpoint URL (for example, `"https://example.com/mcp"`). |
| `headers` | `dict[str, str] \| None` | `None` | Optional HTTP headers sent with connection requests (such as `Authorization`). |
| `timeout` | `float` | `30.0` | HTTP request timeout in seconds (not forwarded by local agent configs; set `timeout_seconds` instead). |
| `sse_read_timeout` | `float` | `300.0` | Maximum idle wait time in seconds for SSE response streams (not forwarded by local agent configs; set `timeout_seconds` instead). |
| `terminate_on_close` | `bool` | `True` | Session-termination flag on close (not forwarded by local agent configs). |
| `type` | `Literal["http"]` | `"http"` | Transport discriminator (fixed to `"http"`). |
| `timeout_seconds` | `int \| None` | `None` | Optional timeout in seconds for connecting to the server and listing its tools (defaults to `300` seconds when `None`). |
| `enabled_tools` | `list[str] \| None` | `None` | Explicit allowlist of tool names to expose from this server. Mutually exclusive with `disabled_tools`. |
| `disabled_tools` | `list[str] \| None` | `None` | Explicit denylist of tool names to hide from this server. Mutually exclusive with `enabled_tools`. |
| `force_all_tools_eager` | `bool` | `False` | When `True`, loads all active tool declarations eagerly into the model prompt instead of per-tool schemas for on-demand loading. |

## Notes

- This is the Antigravity SDK's MCP client configuration (Python `mcp_servers=[...]`), distinct from MCP host settings in Claude Code (anthropic-claude-code-extend), Codex (openai-codex), and OpenCode (opencode-usage); the protocol itself is covered by the mcp-spec skill. It does not provide a separate SSE class and does not load `mcp_config.json` from your workspace; MCP setup in the Antigravity App, CLI, and IDE extensions is described in the product MCP guide (https://antigravity.google/docs/mcp).
- Classes are exported from `google.antigravity.types` as subclasses of `types.BaseMcpServerConfig`; `types.McpServerConfig = McpStdioServer | McpStreamableHttpServer`. Multiple servers may be combined as long as each has a distinct `name`. Stdio subprocesses shut down when `async with Agent(config)` exits.
- Setting both `enabled_tools` and `disabled_tools` raises `ValueError`.
- With `force_all_tools_eager=False` (default), the runtime lists active MCP tool names in the prompt, writes each tool's JSON Schema under `<app_data_dir>/mcp/<server>/<tool>.json` for on-demand reading with `view_file`, and dispatches lazy invocations through `call_mcp_tool` (policies and hooks still see `name="<tool>"`, `server_name="<server>"`). Set `True` for small, focused toolsets, or whenever `BuiltinTools.VIEW_FILE` is disabled or blocked by `policy.deny_all()`, `agent_behavior=AgentBehavior.MINIMAL` is used, or `CustomSystemInstructions` replaces the default prompt.
- MCP tool call or resource read results over `10240` bytes (10 KiB) are written to disk instead of inlined. Increase `mcp_max_output_bytes` on `CapabilitiesConfig` (positive integer up to `2**31 - 1`); pair with `force_all_tools_eager=True` when `VIEW_FILE` is disabled.
- Sample: `mcp_tools.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/mcp (retrieved 2026-12-07)

## Related

- [mcp-policies-and-errors.md](./mcp-policies-and-errors.md)
- [capabilities-config.md](./capabilities-config.md)
- [policy-builders.md](./policy-builders.md)
