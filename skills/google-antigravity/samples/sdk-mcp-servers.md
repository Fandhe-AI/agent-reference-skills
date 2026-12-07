---
source: https://antigravity.google/docs/sdk/mcp
---

# SDK MCP Servers

Connect a local stdio MCP server to an SDK agent with `types.McpStdioServer`.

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

## Notes

- The SDK configures MCP only in Python through `mcp_servers=[...]`; it does not load `mcp_config.json` files (see the mcp_config.json sample for the App, CLI, and IDE).
- `@example/sqlite-mcp-server` is the documentation's placeholder package, not a real server to install.
- Supported transports are `McpStdioServer` and `McpStreamableHttpServer`; server names must match `^[a-zA-Z0-9_-]+$`.
- This page covers connecting to MCP servers from the Antigravity SDK; for the protocol itself see the mcp-spec skill, and for Claude Code or Codex MCP setup see the anthropic-claude-code-extend and openai-codex skills.
- Source: https://antigravity.google/docs/sdk/mcp (retrieved 2026-12-07)

## Related

- [SDK MCP servers](../references/sdk/mcp-servers.md)
- [MCP policies and errors](../references/sdk/mcp-policies-and-errors.md)
