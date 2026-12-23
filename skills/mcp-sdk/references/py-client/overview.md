---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/index.md
---

# The Client

A **`Client`** is how a Python program talks to an MCP server.

It is one object with one lifecycle: construct it, enter `async with`, call methods. Every protocol verb (list the tools, call one, read a resource, render a prompt) is an `async` method on it that returns a typed result.

## Signature / Usage

### Your first client

A client needs a server to talk to. This Bookshop is the one every snippet on this page connects to. Save it as `server.py` and leave it running over HTTP:

`server.py`:

```python
from pydantic import BaseModel

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import Completion, CompletionArgument, CompletionContext, PromptReference, ResourceTemplateReference

mcp = MCPServer("Bookshop", instructions="Search the catalog before recommending a book.")

GENRES = ["fiction", "non-fiction", "poetry"]


class Book(BaseModel):
    title: str
    author: str
    year: int


@mcp.tool(title="Search the catalog")
def search_books(query: str, limit: int = 10) -> str:
    """Search the catalog by title or author."""
    return f"Found 3 books matching {query!r} (showing up to {limit})."


@mcp.tool()
def lookup_book(title: str) -> Book:
    """Look up a book by its exact title."""
    if title != "Dune":
        raise ToolError(f"No book titled {title!r} in the catalog.")
    return Book(title="Dune", author="Frank Herbert", year=1965)


@mcp.resource("catalog://genres")
def genres() -> list[str]:
    """The genres the catalog is organised by."""
    return GENRES


@mcp.resource("catalog://genres/{genre}")
def books_in_genre(genre: str) -> str:
    """Every title we stock in one genre."""
    return f"3 books filed under {genre}."


@mcp.prompt(title="Recommend a book")
def recommend(genre: str) -> str:
    """Ask for a recommendation in a genre."""
    return f"Recommend one {genre} book from the catalog and say why."


@mcp.completion()
async def complete_genre(
    ref: PromptReference | ResourceTemplateReference,
    argument: CompletionArgument,
    context: CompletionContext | None,
) -> Completion | None:
    return Completion(values=[genre for genre in GENRES if genre.startswith(argument.value)])
```

```console
uv run mcp run server.py --transport streamable-http
```

That serves it at `http://localhost:8000/mcp`. The client is its own program. Save it as `client.py` and run `python client.py` in a second terminal:

`client.py`:

```python
import anyio

from mcp import Client


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        print(client.server_info)
        print(client.server_capabilities)
        print(client.protocol_version)
        print(client.instructions)


if __name__ == "__main__":
    anyio.run(main)
```

- `Client("http://localhost:8000/mcp")` is given a **URL**, so it connects over Streamable HTTP to the server you just started.
- `async with` is the **lifecycle**. Entering it connects and negotiates; leaving it disconnects. There is no `connect()` / `close()` pair, and a `Client` cannot be reused after the block ends.
- Inside the block the connection facts are already there as plain properties.

#### What you can pass to `Client`

`Client` takes one positional argument and resolves the transport from its type:

- A URL string (`Client("http://localhost:8000/mcp")`): Streamable HTTP, the transport you deploy behind. If the server needs a token, add `auth=` (see **[OAuth](./oauth.md)**).
- A `StdioServerParameters`: the command to launch as a local **subprocess**, spoken to over its stdin and stdout.
- A **transport**: anything you can `async with ... as (read, write)`, such as `streamable_http_client(url, http_client=...)` around your own HTTP client.
- An `MCPServer` (or low-level `Server`) instance: connected **in-process**, with no subprocess and no port. That one is for tests, and **[Testing](../py-get-started/testing.md)** builds on it.

Everything else on this page is identical across all four. Headers, subprocesses, HTTP timeouts, and the `Transport` protocol get their own page: **[Client transports](./transports.md)**.

#### What's on a connected client

Four read-only properties, populated the moment you enter the block:

- `client.server_info`: the server's identity, or `None` for a 2026-era server that does not report one (python-sdk servers do by default). `server_info.name` here is `"Bookshop"`, `server_info.version` is whatever the server reports.
- `client.server_capabilities`: what the server can do (`tools`, `resources`, `prompts`, `completions`, ...). A capability the server doesn't have is `None`. Capabilities that `ServerCapabilities` has no field for, such as `events` from MCP Events, are in `client.server_capabilities.model_extra`.
- `client.protocol_version`: the protocol version the two sides agreed on. Here it is `"2026-07-28"`.
- `client.instructions`: the server's `instructions=` string, or `None` if it didn't set one (see **[Server instructions](../py-servers/tools.md#server-instructions)**).

You never picked a protocol version. By default the `Client` probes the server and falls back to the classic handshake on older ones, so one client works against any era of server. When you need to control that, **[Protocol versions](../py-get-started/protocol-versions.md)** has the whole story.

### Listing tools

`client.py`:

```python
import anyio

from mcp import Client


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.list_tools()
        for tool in result.tools:
            print(tool.name)
            print(tool.title)
            print(tool.description)
            print(tool.input_schema)


if __name__ == "__main__":
    anyio.run(main)
```

`list_tools()` returns a `ListToolsResult`; the tools are in `.tools`. Each one is the complete definition a host would hand to a model. Here is the first:

```python
tool.name          # 'search_books'
tool.title         # 'Search the catalog'
tool.description   # 'Search the catalog by title or author.'
```

and `tool.input_schema` is the JSON Schema the server derived from the function's type hints:

```json
{
  "type": "object",
  "properties": {
    "query": {"type": "string"},
    "limit": {"default": 10, "type": "integer"}
  },
  "required": ["query"]
}
```

That schema is everything a UI needs to render an argument form, and everything a model needs to produce valid arguments.

The second tool, `lookup_book`, was registered without a `title=`, so its `tool.title` is `None`.

### Calling a tool

`call_tool(name, arguments)` runs the tool and gives you back a `CallToolResult`.

`client.py`:

```python
import anyio

from mcp import Client
from mcp.types import TextContent


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.call_tool("lookup_book", {"title": "Dune"})

        for block in result.content:
            if isinstance(block, TextContent):
                print(block.text)

        print(result.structured_content)
        print(result.is_error)


if __name__ == "__main__":
    anyio.run(main)
```

The server's `lookup_book` returns a Pydantic `Book`. Here is what the client sees:

```python
result.content             # [TextContent(type='text', text='{"title":"Dune","author":"Frank Herbert","year":1965}')]
result.structured_content  # {'title': 'Dune', 'author': 'Frank Herbert', 'year': 1965}
result.is_error            # False
```

One return value, three things to read. Each has a different consumer.

#### `content`: what the model reads

`content` is a `list` of **content blocks**, and a content block is a union: `TextContent`, `ImageContent`, `AudioContent`, `ResourceLink`, or `EmbeddedResource`. A tool can return several, of different kinds.

That is why `main` narrows with `isinstance(block, TextContent)` before touching `block.text`. Notice there is no `.text` outside the `isinstance`: the type checker won't allow it, because `ImageContent` has `.data`, not `.text`. The union is honest about what a tool is allowed to send you; your code should be too.

#### `structured_content`: what your application reads

`structured_content` is the tool's return value as JSON, matching the tool's declared `output_schema`. No string parsing, no guessing.

When both are present they say the same thing twice on purpose: `content` is for a model, `structured_content` is for code. Where the structured half comes from, and how to control it, is the **[Structured Output](../py-servers/structured-output.md)** page.

`call_tool` checks `structured_content` against the `output_schema` and raises a `RuntimeError` if it doesn't match. If you haven't listed the tool yet, it sends a `tools/list` request to get the schema.

To skip the check and that request, use `Client(url, validate_tool_results=False)`. That's useful when a server's schema is out of date, or when you're only passing results along.

#### `is_error`: whether the tool failed

A tool that raises does **not** raise in your client. It comes back as an ordinary result with `is_error=True`.

### Resources

The resource verbs come in pairs: two ways to list, one way to read.

`client.py`:

```python
import anyio

from mcp import Client
from mcp.types import TextResourceContents


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        listed = await client.list_resources()
        print([resource.uri for resource in listed.resources])

        templates = await client.list_resource_templates()
        print([template.uri_template for template in templates.resource_templates])

        result = await client.read_resource("catalog://genres/poetry")
        for contents in result.contents:
            if isinstance(contents, TextResourceContents):
                print(contents.text)


if __name__ == "__main__":
    anyio.run(main)
```

- `list_resources()` returns the **concrete** resources, the ones with a fixed URI. Here: `['catalog://genres']`.
- `list_resource_templates()` returns the **parameterised** ones. Here: `['catalog://genres/{genre}']`. They are two different lists because a template isn't readable until you fill it in.
- `read_resource(uri)` takes a plain `str` URI and works on both: pass `"catalog://genres/poetry"` and the server matches it to the template.

`read_resource` returns `contents`, a list of `TextResourceContents` or `BlobResourceContents`. Same idea as tool content: narrow with `isinstance`, then read `.text` (or `.blob`).

A client can also be told when a resource changes. On 2025-era connections that is `subscribe_resource(uri)` / `unsubscribe_resource(uri)` - a method pair `MCPServer` doesn't implement, so on the 2026-07-28 wire (where those verbs no longer exist) the request answers `-32601`, *Method not found*. The 2026 replacement is a `subscriptions/listen` stream, which `MCPServer` *does* serve - `server_capabilities.resources.subscribe` is `True` there - and consuming it with `client.listen(...)` is this section's **[Subscriptions](./subscriptions.md)** page.

### Prompts

`client.py`:

```python
import anyio

from mcp import Client


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        listed = await client.list_prompts()
        print(listed.prompts)

        result = await client.get_prompt("recommend", {"genre": "poetry"})
        for message in result.messages:
            print(message.role, message.content)


if __name__ == "__main__":
    anyio.run(main)
```

`list_prompts()` tells you what the server offers and what each prompt needs:

```python
prompt.name        # 'recommend'
prompt.title       # 'Recommend a book'
prompt.arguments   # [PromptArgument(name='genre', required=True)]
```

`get_prompt(name, arguments)` renders it. The arguments dict is `str -> str`: prompt arguments are always strings. The result is `messages`, a list of `PromptMessage`, each with a `role` and a `content` block:

```python
message.role     # 'user'
message.content  # TextContent(type='text', text='Recommend one poetry book from the catalog and say why.')
```

A host hands those messages straight to the model. That is the whole feature.

### Completions

A server with a completion handler can autocomplete prompt and resource-template arguments as the user types.

`client.py`:

```python
import anyio

from mcp import Client
from mcp.types import PromptReference


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.complete(
            ref=PromptReference(type="ref/prompt", name="recommend"),
            argument={"name": "genre", "value": "p"},
        )
        print(result.completion.values)


if __name__ == "__main__":
    anyio.run(main)
```

- `ref` says *which* prompt or template you're filling in: a `PromptReference` or a `ResourceTemplateReference`.
- `argument` is `{"name": ..., "value": ...}`: the argument and what the user has typed so far.

The answer is in `result.completion.values`. Type `"p"` and the server comes back with `['poetry']`. The server side, and how a handler uses the *other* already-filled arguments to narrow its suggestions, is the **[Completions](../py-servers/completions.md)** page.

### Pagination

Every `list_*` method takes a `cursor=` keyword and every result carries a `next_cursor`. When `next_cursor` is `None`, you have everything.

`client.py`:

```python
import anyio

from mcp import Client
from mcp.types import Tool


async def list_all_tools(client: Client) -> list[Tool]:
    tools: list[Tool] = []
    cursor: str | None = None
    while True:
        page = await client.list_tools(cursor=cursor)
        tools.extend(page.tools)
        if page.next_cursor is None:
            return tools
        cursor = page.next_cursor


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        tools = await list_all_tools(client)
        print([tool.name for tool in tools])


if __name__ == "__main__":
    anyio.run(main)
```

`list_all_tools` is correct against every server. `MCPServer` returns everything in one page, so `next_cursor` is `None` and the loop runs once, which is why most code never writes it. Servers that genuinely page, and the rules cursors obey, are in **[Pagination](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/pagination.md)**.

### Timeouts

By default a call has **no time limit**. If a tool hangs, `call_tool` keeps waiting.

Set one with `read_timeout_seconds`:

`client.py`:

```python
import anyio

from mcp import Client, RequestTimeoutError


async def search(client: Client) -> None:
    try:
        result = await client.call_tool("search_books", {"query": "dune"}, read_timeout_seconds=120)
        print(result.structured_content)
    except RequestTimeoutError:
        print("The search took too long.")


async def main() -> None:
    async with Client("http://localhost:8000/mcp", read_timeout_seconds=30) as client:
        await search(client)


if __name__ == "__main__":
    anyio.run(main)
```

- On the `Client`, it is how long each request waits for its response. Here, `30` seconds.
- On `call_tool`, it replaces that limit for one call. The search gets `120`.
- When time runs out, the call raises `RequestTimeoutError` with a message like `Request 'tools/call' timed out`. The client is still usable.

Progress notifications don't reset the timeout, so set it long enough for the whole call.

On a timeout the client also cancels the request, but the tool may finish anyway, so be careful about retrying one that changes something. **[Cancellation](../py-handlers/cancellation.md)** explains what happens on the server.

### Timeout, connection and session errors

`RequestTimeoutError` is one of three exceptions, all imported from `mcp`, that tell you what happened to the request:

- `RequestTimeoutError`: `read_timeout_seconds` ran out. You can keep using the client.
- `ConnectionClosedError`: a stdio server exited, or an open SSE stream ended, before the response arrived. You can opt in to getting it for other [network errors](#network-errors) too.
- `SessionNotFoundError`: the server no longer has your session (only 2025-era HTTP connections have one), usually because it restarted or the session expired. Leave the `async with` block and connect with a new `Client`.

All three are subclasses of `MCPError`, so catch them first.

Check the exception's **class**, not `error.code`. A server can use the same codes for its own errors, and those arrive as a plain `MCPError`.

#### Network errors

Over Streamable HTTP, a dropped or refused connection closes the **whole client**, unless the server had started streaming its response. `httpx2`'s own error comes out of the `async with` block in an `ExceptionGroup`, so catch it around the block with `except* httpx2.TransportError`.

To make a network error fail only the affected call, pass `keep_open_on_network_error=True`:

`client.py`:

```python
import anyio

from mcp import Client, ConnectionClosedError


async def search(client: Client, query: str) -> None:
    try:
        result = await client.call_tool("search_books", {"query": query})
        print(result.structured_content)
    except ConnectionClosedError:
        print(f"Lost the connection while searching for {query}.")


async def main() -> None:
    async with Client("http://localhost:8000/mcp", keep_open_on_network_error=True) as client:
        await search(client, "dune")
        await search(client, "emma")


if __name__ == "__main__":
    anyio.run(main)
```

- The call raises `ConnectionClosedError`, with the `httpx2` error as its `__cause__`.
- The client stays open. Other calls carry on, and you can make new ones.
- Nothing is retried. If the client fails to send the result of a [callback](./callbacks.md), the server keeps waiting for it, so set a [timeout](#timeouts) too.
- Failing to connect still raises from `async with`. Catch that with `except* ConnectionClosedError`.

If you [build the transport yourself](./transports.md#bring-your-own-httpx2asyncclient), pass the keyword to `streamable_http_client` instead.

### In tests

Every `client.py` on this page reached `server.py` over HTTP. In a test you skip the network and hand `Client` the server object itself: `from server import mcp`, then `Client(mcp)`. No process, no port, and every method above works the same.

There is one constructor flag built for that: `Client(mcp, raise_exceptions=True)`. It only has an effect on in-process connections, and **[Testing](../py-get-started/testing.md)** is the page that explains it and builds the whole pattern around it.

### Recap

- `Client(x)` connects over Streamable HTTP to a URL string, launches a subprocess for a `StdioServerParameters`, enters a transport directly, and in tests takes the server object itself.
- `async with` is the whole lifecycle. Inside it, `server_capabilities` and `protocol_version` are already populated; `server_info` and `instructions` are too when the server provides them.
- `list_tools()` gives you each tool's `name`, `title`, `description` and `input_schema`.
- `call_tool()` returns `content` for the model, `structured_content` for your code, and `is_error`. A raising tool is a result, not an exception.
- `content` is a union of block types; narrow with `isinstance` before reading.
- `list_resources` / `list_resource_templates` / `read_resource`, `list_prompts` / `get_prompt`, and `complete` round out the verbs.
- Every `list_*` takes `cursor=`; loop until `next_cursor` is `None`.
- A call has no time limit until you set `read_timeout_seconds`, on the `Client` or on one `call_tool`.
- `RequestTimeoutError`, `ConnectionClosedError` and `SessionNotFoundError` are subclasses of `MCPError`, so catch them before `MCPError`.
- `keep_open_on_network_error=True` makes a network error fail one call instead of closing the client.

The things a server can ask the *client* for, and how you answer them, are **[Client callbacks](./callbacks.md)**.

## Notes

- Tip (section: What's on a connected client): `client.session` is the underlying `ClientSession`, the low-level escape hatch. You won't need it for anything on this page.
- Tip (section: Listing tools): `title` is optional, so a UI showing tools to a human has to pick: the `title` if there is one, the `name` if not. `from mcp.shared.metadata_utils import get_display_name` does exactly that, for tools, resources, resource templates and prompts.
- Check (section: is_error: whether the tool failed): Ask `lookup_book` for `"Solaris"` (a title that isn't in the catalog) and the function raises `ToolError`. The call still returns normally:

  ```python
  result.is_error            # True
  result.content             # [TextContent(type='text', text="Error executing tool lookup_book: No book titled 'Solaris' in the catalog.")]
  result.structured_content  # None
  ```

  The `ToolError`'s message landed in `content`, where the **model** can read it and try again. That is deliberate: a tool error is part of the conversation, not a crash. (Had the tool crashed with some other exception, `content` would say only `Error executing tool lookup_book`.) Always look at `is_error` before you trust `structured_content`.
- Warning (section: is_error: whether the tool failed): `is_error=True` covers more than your own `raise`. Ask for a tool the server doesn't even have (`call_tool("does_not_exist", {})`) and nothing raises. You get the same shape back, `is_error=True` with `Unknown tool: does_not_exist` in `content`. A `Client` method raises `MCPError` when the server answers with a JSON-RPC **error** instead of a result, and **[Handling errors](../py-servers/handling-errors.md)** covers when a server produces which.
- Info (section: Timeouts): The HTTP client has a read timeout of its own, 300 seconds when you pass a URL. It resets whenever the server sends data, including keep-alives. If your server can go longer without sending anything, also raise `timeout=` on **[your own `httpx2.AsyncClient`](./transports.md#bring-your-own-httpx2asyncclient)**.
- Warning (section: Timeout, connection and session errors): The tool may have run even if you got no response. Only retry a call that is safe to repeat.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/index.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial001_client.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial004.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial005.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial006.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial007.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial008.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client/tutorial009.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [OAuth](./oauth.md)
- [Testing](../py-get-started/testing.md)
- [Client transports](./transports.md)
- [Tools](../py-servers/tools.md)
- [Protocol versions](../py-get-started/protocol-versions.md)
