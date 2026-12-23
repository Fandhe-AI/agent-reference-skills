---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/extensions.md
---

# Using extensions

An **extension** adds an optional feature to MCP. The feature works when both the server and the client support it.

The SDK includes two extensions, and you can install others as Python packages:

- **[Skills](./skills.md)** lets a server give an agent instructions for a task, such as handling a refund.
- **[MCP Apps](./apps.md)** lets a tool show the user an interactive HTML interface.

Extensions are off by default. To enable one, pass it in `extensions=[...]` when you create your server or client.

The examples on this page use Skills, which needs the `skills` extra:

```bash
uv add "mcp[cli,skills]"
```

## Signature / Usage

### On a server

Create the extension and pass it to `MCPServer`:

`server.py`:

```python
from pathlib import Path

from mcp.extensions.skills.server import Skills
from mcp.server import MCPServer

mcp = MCPServer("Bookshop", extensions=[Skills(Path(__file__).parent / "skills")])


@mcp.tool()
def get_order(order_id: str) -> str:
    """Look up an order."""
    return f"Order {order_id}: Dune, $12.00, delivered 9 days ago."


@mcp.tool()
def request_refund(order_id: str, reason: str) -> str:
    """Ask the shop to refund an order."""
    return f"Refund requested for order {order_id}: {reason}"
```

Each extension takes its own arguments. `Skills` takes the directory that contains your skills. Create a skill there:

`skills/refunds/SKILL.md`:

```markdown
---
name: refunds
description: Handle a refund. Use when a customer wants to return a book.
---

Call `get_order`. If the book arrived in the last 30 days, call `request_refund`.
```

Enabling the extension changes two things:

- The server handles new requests. For example, Skills adds a request that lists the server's skills.
- The server lists the extension in its **capabilities**, which tell clients what the server supports.

A client that doesn't support Skills can still connect and call the tools.

### On a client

The client uses a different class from the server. For Skills, it is `SkillsClientExtension`:

`client.py`:

```python
import anyio

from mcp import Client
from mcp.extensions.skills.client import SkillsClientExtension


async def main() -> None:
    async with Client("http://localhost:8000/mcp", extensions=[SkillsClientExtension()]) as client:
        skills = client.extension(SkillsClientExtension)
        result = await skills.list_skills()
        for skill in result.skills:
            print(f"{skill.name}: {skill.description}")


if __name__ == "__main__":
    anyio.run(main)
```

- `extensions=[SkillsClientExtension()]` enables the extension. The client tells the server that it supports Skills.
- `client.extension(SkillsClientExtension)` finds the extension that you enabled, and returns the object that sends its requests: here, a `SkillsClient`. It works only inside the `async with` block.
- `skills.list_skills()` asks the server for its skills.

Start the server:

```console
uv run mcp run server.py --transport streamable-http
```

Then run `uv run client.py` in a second terminal:

```text
refunds: Handle a refund. Use when a customer wants to return a book.
```

#### Checking that a server supports an extension

Every extension has an **identifier**, such as `io.modelcontextprotocol/skills`. If you connect to servers that you don't control, look for the identifier in the server's capabilities before you use the extension:

```python
def supports_skills(client: Client) -> bool:
    extensions = client.server_capabilities.extensions or {}
    return "io.modelcontextprotocol/skills" in extensions
```

#### Extensions without a client class

MCP Apps has no client class, because your own code displays the HTML. To tell the server that your client supports MCP Apps, use `advertise()`. It takes the identifier and any settings that the extension's specification requires, and returns an extension to pass to `Client`:

```python
from mcp import Client
from mcp.client import advertise

apps = advertise("io.modelcontextprotocol/ui", {"mimeTypes": ["text/html;profile=mcp-app"]})
client = Client("http://localhost:8000/mcp", extensions=[apps])
```

### On the low-level Server

**[The low-level Server](./low-level-server.md)** has no `extensions` argument. Call `apply_extensions` once, with all of your extensions, before the server starts:

`server.py`:

```python
from pathlib import Path

from mcp.extensions.skills.server import Skills
from mcp.server import Server, apply_extensions

server = Server("Bookshop")
apply_extensions(server, [Skills(Path(__file__).parent / "skills")])
```

An extension that adds tools, such as MCP Apps, works only on `MCPServer`.

### Before you enable an extension

An extension runs in your process. It can read and change requests and results, even after your own **[middleware](./middleware.md)** has checked them, so enable only extensions that you trust.

`client.extension()` and `apply_extensions` are [provisional](./extension-points.md#provisional-apis), which means they may change in a 2.x minor release.

### Writing your own

To add your own feature to MCP, see **[Writing an extension](./writing-extensions.md)**.

### Recap

- Pass extensions in `extensions=[...]` to `MCPServer` or `Client`. For the low-level `Server`, call `apply_extensions`.
- `client.extension(...)` returns the object that sends an extension's requests.
- `client.server_capabilities.extensions` tells you which extensions a server supports.

## Notes

- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/extensions.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/skills/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/extensions/skills_client.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/skills/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [Skills](./skills.md)
- [MCP Apps](./apps.md)
- [The low-level Server](./low-level-server.md)
- [Middleware](./middleware.md)
- [Extension points](./extension-points.md)
