---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/index.md
---

# MCP Python SDK

**The official Python SDK for building MCP servers and clients.**

## Signature / Usage

### What is MCP?

The [Model Context Protocol](https://modelcontextprotocol.io) lets you build servers that expose data and functionality to LLM applications in a secure, standardized way. Think of it like a web API, but designed for LLM interactions. With this SDK you can:
- **Build MCP servers** that expose tools, resources, and prompts to any MCP host.
- **Build MCP clients** that connect to any MCP server.
- Speak every standard transport: stdio, Streamable HTTP, and SSE.

### Features

- **Schemas from type hints.** Write [tools](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/servers/tools.md), [resources](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/servers/resources.md) and [prompts](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/servers/prompts.md) as Python functions. The SDK generates the schemas and validates the arguments.
- **Works with any MCP host.** [Connect your server](./real-host.md) to Claude, Cursor, VS Code and others. Your server supports the current protocol version and [earlier versions](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/legacy-clients.md).
- **Local or remote.** [Run your server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/index.md) over stdio or Streamable HTTP, or [add it to a FastAPI or Starlette app](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/asgi.md).
- **A client with OAuth.** [Connect to any MCP server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/index.md). The [OAuth client](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/oauth.md) gets, stores and refreshes access tokens for you.
- **Ready for production.** Require [authorization](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/authorization.md), trace requests with [OpenTelemetry](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/opentelemetry.md) and [run multiple workers](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/deploy.md).
- **Extensions.** Add interactive UIs with [MCP Apps](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/apps.md), serve [Skills](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/skills.md) or [write your own extension](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/writing-extensions.md).
- **Easy to test.** [Call your server from pytest](./testing.md) in memory, with no subprocess or port.

### Requirements

Python 3.11+.

### Installation

uv:
```bash
uv add "mcp[cli]"
```

pip:
```bash
pip install "mcp[cli]"
```

The `[cli]` extra gives you the `mcp` command; you'll want it for development. See [Installation](./installation.md) for what each dependency is for.

### Example

#### Create it

Create a file `server.py`:

`server.py`:
```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


@mcp.resource("greeting://{name}")
def greeting(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}!"
```

That's a complete MCP server.

It exposes one **tool**, `add`, and one templated **resource**, `greeting://{name}`.

#### Run it

```console
uv run mcp dev server.py
```

This starts your server and opens the [MCP Inspector](https://github.com/modelcontextprotocol/inspector), an interactive UI for poking at it. Open the URL it prints.

#### Try it

In the Inspector, go to **Tools** and call `add` with `a=1`, `b=2`.

You get `3` back.

The Inspector built that form (a required integer field for `a`, another for `b`) from your type hints. So will Claude, and every other MCP host.

Now go to **Resources** and read `greeting://World`:
```text
Hello, World!
```

## Notes

- **These docs are for v2**: Coming from v1? See **[What's new in v2](./whats-new.md)**, the **[Migration Guide](./migration-1.md)** or the **[v1 docs](https://py.sdk.modelcontextprotocol.io/v1/)**.
- Note (section: Run it): The Inspector is a Node.js app, so `mcp dev` needs `npx` on your `PATH`.
- Omitted: the download statistics and project list paragraph, the request to star the repository, the Recap section, the closing list of links to other documentation pages (which includes the llms.txt links), and emoji.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/index.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/index/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [Installation](./installation.md)
- [First steps](./first-steps.md)
- [What's new in v2](./whats-new.md)
