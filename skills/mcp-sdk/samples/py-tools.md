---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/tools/server.py
---

# Tools server with an in-process client (Python)

A server with a structured-output tool and a plain text tool, and a client that connects to it in-process and asserts schemas, annotations and results.

## Signature / Usage

### `server.py`

Adapted (not in the official docs): the repository-only `stories._hosting` helper is replaced with `MCPServer.run()`.

```python
"""Tools primitive: register, list, call, structured output, annotations."""

from typing import Literal

from pydantic import BaseModel

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations


class CalcResult(BaseModel):
    op: str
    result: float


def build_server() -> MCPServer:
    mcp = MCPServer("tools-example")

    @mcp.tool(
        title="Calculator",
        description="Apply an arithmetic operation to two numbers.",
        annotations=ToolAnnotations(read_only_hint=True, idempotent_hint=True),
    )
    def calc(op: Literal["add", "sub", "mul"], a: float, b: float) -> CalcResult:
        result = a + b if op == "add" else a - b if op == "sub" else a * b
        return CalcResult(op=op, result=result)

    @mcp.tool(description="Echo the input back as plain text.", structured_output=False)
    def echo(text: str) -> str:
        return text

    return mcp


if __name__ == "__main__":
    build_server().run()
```

### `client.py`

Adapted (not in the official docs): the repository-only `stories._harness` helper is replaced with an in-process `Client(build_server())`.

```python
"""List tools, inspect schemas + annotations, call both tools, assert structured output."""

import anyio
from server import build_server

from mcp.client import Client
from mcp.types import TextContent


async def main() -> None:
    async with Client(build_server()) as client:
        listed = await client.list_tools()
        by_name = {t.name: t for t in listed.tools}
        assert set(by_name) == {"calc", "echo"}

        calc = by_name["calc"]
        assert calc.annotations is not None and calc.annotations.read_only_hint is True
        assert calc.annotations.idempotent_hint is True
        assert calc.output_schema is not None
        assert set(calc.input_schema.get("required", ())) >= {"op", "a", "b"}
        assert by_name["echo"].output_schema is None

        result = await client.call_tool("calc", {"op": "add", "a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"op": "add", "result": 5.0}, result

        echoed = await client.call_tool("echo", {"text": "hi"})
        assert echoed.structured_content is None
        assert isinstance(echoed.content[0], TextContent) and echoed.content[0].text == "hi"


if __name__ == "__main__":
    anyio.run(main)
```

### Run it

The client connects in memory to the server object, in the same Python process, so this is also the shape of a test:

Adapted (not in the official docs): commands for this page.

```bash
uv add "mcp[cli]"
uv run python client.py

# To serve the same file to a host over stdio:
uv run python server.py
```

## Notes

- Adapted: the original server and client import `stories._hosting` and `stories._harness`, scaffolding that exists only in the SDK repository. The server now calls `MCPServer.run()`, which serves stdio by default, and the client passes the server object to `Client`, as in [Testing](../references/py-get-started/testing.md).
- `structured_output=False` turns off the `{"result": ...}` wrapper, so `echo` has no output schema and no `structured_content`.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/tools/server.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/examples/stories/tools/client.py (pinned to v2.4.1, retrieved 2026-12-23)
- License: MIT.

## Related

- [Tools](../references/py-servers/tools.md)
- [Structured Output](../references/py-servers/structured-output.md)
- [Testing](../references/py-get-started/testing.md)
