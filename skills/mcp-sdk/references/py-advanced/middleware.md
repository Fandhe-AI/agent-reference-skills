---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/middleware.md
---

# Middleware

A **middleware** is one async function that wraps every message your server receives.

You write it as `async (ctx, call_next)` and append it to `server.middleware`. To wrap one method with typed params and results, [subclass `MethodMiddleware`](#showing-different-tools-to-different-users). For clients, see **[Client middleware](../py-client/middleware.md)**.

`MCPServer` takes the list at construction (`MCPServer(name, middleware=[...])`) and exposes it as `mcp.middleware`; the low-level `Server` exposes the same list as `server.middleware`. Some of the examples use the low-level `Server`; if `Server(name, on_call_tool=...)` is new to you, read **[The low-level Server](./low-level-server.md)** first.

## Signature / Usage

### A timing middleware

One server, one tool, one middleware that logs how long each message took:

`server.py`:

```python
import logging
import time

from mcp.server import Server, ServerRequestContext
from mcp.server.context import CallNext, HandlerResult
from mcp.types import (
    CallToolRequestParams,
    CallToolResult,
    ListToolsResult,
    PaginatedRequestParams,
    TextContent,
    Tool,
)

logger = logging.getLogger(__name__)


async def on_list_tools(ctx: ServerRequestContext, params: PaginatedRequestParams | None) -> ListToolsResult:
    return ListToolsResult(
        tools=[
            Tool(
                name="search_books",
                description="Search the catalog by title or author.",
                input_schema={
                    "type": "object",
                    "properties": {"query": {"type": "string"}},
                    "required": ["query"],
                },
            )
        ]
    )


async def on_call_tool(ctx: ServerRequestContext, params: CallToolRequestParams) -> CallToolResult:
    query = (params.arguments or {})["query"]
    return CallToolResult(content=[TextContent(type="text", text=f"Found 3 books matching {query!r}.")])


async def log_timing(ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult:
    start = time.perf_counter()
    try:
        return await call_next(ctx)
    finally:
        elapsed_ms = (time.perf_counter() - start) * 1000
        logger.info("%s took %.1f ms", ctx.method, elapsed_ms)


server = Server("Bookshop", on_list_tools=on_list_tools, on_call_tool=on_call_tool)
server.middleware.append(log_timing)
```

- `ctx` is the same `ServerRequestContext` your handlers receive. `ctx.method` is the raw method string; `ctx.params` are the raw params, **before** any validation.
- `call_next(ctx)` runs the rest of the chain: validation, the handler lookup, your handler. Return what it returned and the response is untouched.
- The `try`/`finally` is deliberate: a handler that raises is still timed, because the failure reaches your middleware as the exception out of `call_next`.
- `server.middleware.append(...)` registers it. The list runs outermost-first, so `middleware[0]` is the one closest to the wire.

#### Try it

Connect a client, list the tools, call one. Your log has **three** lines:

```text
server/discover took 18.3 ms
tools/list took 0.1 ms
tools/call took 0.1 ms
```

You made two calls and got three lines. The first is `server/discover`: the request the client sent to set the connection up, before you asked for anything.

That is the point. Middleware wraps **every** inbound message:

- The connection setup: `server/discover`, or `initialize` and `notifications/initialized` on a legacy session.
- Every request and every notification that reaches the server. For a notification, `ctx.request_id is None`, `call_next(ctx)` returns `None`, and whatever you return is discarded. (On `2026-07-28`, over Streamable HTTP and in-process connections, a notification reaches the server only if it is registered as a [`Method`](./writing-extensions.md#sending-notifications).)
- Even a method the server has no handler for: `call_next` raises the `MCPError(-32601, "Method not found")` *through* your middleware on its way to the client.

### A concurrency cap

A middleware doesn't have to call `call_next(ctx)`. Raise an `MCPError` instead and that one message is **refused**: the connection stays up and the next message goes through.

Say every search holds a connection from a pool of four. This middleware lets four tool calls run at once and refuses the fifth:

`server.py`:

```python
from typing import Any

from mcp import MCPError
from mcp.server import Server, ServerRequestContext
from mcp.server.context import CallNext, HandlerResult, ServerMiddleware
from mcp.types import (
    CallToolRequestParams,
    CallToolResult,
    ListToolsResult,
    PaginatedRequestParams,
    TextContent,
    Tool,
)

# MCP defines no "busy" error, so this server picks its own code.
SERVER_BUSY = 1


async def on_list_tools(ctx: ServerRequestContext, params: PaginatedRequestParams | None) -> ListToolsResult:
    return ListToolsResult(
        tools=[
            Tool(
                name="search_books",
                description="Search the catalog by title or author.",
                input_schema={
                    "type": "object",
                    "properties": {"query": {"type": "string"}},
                    "required": ["query"],
                },
            )
        ]
    )


async def on_call_tool(ctx: ServerRequestContext, params: CallToolRequestParams) -> CallToolResult:
    query = (params.arguments or {})["query"]
    return CallToolResult(content=[TextContent(type="text", text=f"Found 3 books matching {query!r}.")])


def max_concurrent_tool_calls(limit: int) -> ServerMiddleware[Any]:
    running = 0

    async def middleware(ctx: ServerRequestContext, call_next: CallNext) -> HandlerResult:
        nonlocal running
        if ctx.method != "tools/call":
            return await call_next(ctx)
        if running >= limit:
            raise MCPError(code=SERVER_BUSY, message=f"Server busy: tool call limit reached ({limit} in progress).")
        running += 1
        try:
            return await call_next(ctx)
        finally:
            running -= 1

    return middleware


server = Server("Bookshop", on_list_tools=on_list_tools, on_call_tool=on_call_tool)
server.middleware.append(max_concurrent_tool_calls(4))
```

- Only `tools/call` is counted, so the server keeps answering `server/discover` and `tools/list` while it refuses tool calls.
- MCP defines no "server busy" error code, so `SERVER_BUSY` is this server's own.
- Refusing tells the client straight away that the server is overloaded. If you'd rather make callers wait, hold an `anyio.CapacityLimiter` around `call_next(ctx)` instead.

A raised `MCPError` goes to the client application, not to the model. If the model should read the message, return a tool result with `is_error=True` instead: that is **Answer**, below.

### Showing different tools to different users

Say customers and staff use the same server, but only staff should see or call `restock`.

Subclass `MethodMiddleware`, which has a **hook** for each method, with typed params and results. These two hooks look for the `staff` scope in the caller's [access token](../py-run/authorization.md#the-callers-identity):

`server.py`:

```python
from mcp.server import MCPServer, MethodHandler, MethodMiddleware, ServerRequestContext
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.types import (
    CallToolRequestParams,
    CallToolResult,
    ListToolsResult,
    PaginatedRequestParams,
    Result,
    TextContent,
)


def can_use(tool_name: str) -> bool:
    token = get_access_token()
    return tool_name != "restock" or (token is not None and "staff" in token.scopes)


class StaffOnly(MethodMiddleware):
    async def on_list_tools(
        self,
        ctx: ServerRequestContext,
        params: PaginatedRequestParams,
        call_next: MethodHandler[PaginatedRequestParams, ListToolsResult],
    ) -> ListToolsResult:
        result = await call_next(ctx, params)
        result.tools = [tool for tool in result.tools if can_use(tool.name)]
        result.cache_scope = "private"
        return result

    async def on_call_tool(
        self,
        ctx: ServerRequestContext,
        params: CallToolRequestParams,
        call_next: MethodHandler[CallToolRequestParams, Result],
    ) -> Result:
        if not can_use(params.name):
            reason = TextContent(text="Staff only.")
            return CallToolResult(content=[reason], is_error=True)
        return await call_next(ctx, params)


mcp = MCPServer("Bookshop", middleware=[StaffOnly()])


@mcp.tool()
def search_books(query: str) -> str:
    """Search the catalog by title or author."""
    return f"Found 3 books matching {query!r}."


@mcp.tool()
def restock(title: str) -> str:
    """Order more copies of a book."""
    return f"Restocked {title}."
```

- The list differs between users, so `on_list_tools` sets `cache_scope` to `"private"`. That stops a [shared cache](../py-client/caching.md) from serving one user's list to another.
- A client can call a tool that isn't listed, so `on_call_tool` checks too. It returns an error result, because `ToolError` works only inside a tool.
- Until you set up **[Authorization](../py-run/authorization.md)**, no caller has a token, so everyone sees only `search_books`.

Prompts and resources have hooks too. Any hook can edit `params` or the result, return its own result, or raise `MCPError` to refuse.

| Feature | Hooks |
| --- | --- |
| Tools | `on_list_tools`, `on_call_tool` |
| Prompts | `on_list_prompts`, `on_get_prompt` |
| Resources | `on_list_resources`, `on_list_resource_templates`, `on_read_resource` |
| Completions | `on_completion` |
| Subscriptions | `on_subscriptions_listen` |

### Limiting the size of tool results

One broad search can return enough text to fill the model's context window. To set one limit for all your tools, check the result in `on_call_tool`:

`server.py`:

```python
from mcp.server import MCPServer, MethodHandler, MethodMiddleware, ServerRequestContext
from mcp.types import CallToolRequestParams, CallToolResult, Result, TextContent

MAX_CHARACTERS = 50_000


class LimitResultSize(MethodMiddleware):
    async def on_call_tool(
        self,
        ctx: ServerRequestContext,
        params: CallToolRequestParams,
        call_next: MethodHandler[CallToolRequestParams, Result],
    ) -> Result:
        result = await call_next(ctx, params)
        if isinstance(result, CallToolResult):
            size = sum(len(block.text) for block in result.content if block.type == "text")
            if size > MAX_CHARACTERS:
                reason = "The tool ran, but its result is too long. Ask for less data."
                return CallToolResult(content=[TextContent(text=reason)], is_error=True)
        return result


mcp = MCPServer("Bookshop", middleware=[LimitResultSize()])

CATALOG = [f"Book {n}" for n in range(10_000)]


@mcp.tool()
def search_books(query: str) -> str:
    """Search the catalog by title."""
    return "\n".join(title for title in CATALOG if query in title)
```

A search for `Book` matches all 10,000 titles, so the model gets the error and can try a narrower query.

The `isinstance` check is there because a tool call can also return an `InputRequiredResult`, or a `Result` from an extension. `on_get_prompt` and `on_read_resource` need a similar check.

### Stopping notifications when a user loses access

A `subscriptions/listen` stream can stay open for hours. If you check permissions only [when it opens](../py-handlers/subscriptions.md#deciding-who-may-watch), a user who loses access to a resource is still told each time it changes.

To check before each notification is sent, add an `OutgoingMiddleware`:

`server.py`:

```python
from typing import Any

from mcp.server import MCPMessage, MCPServer, OutgoingMiddleware, SendNext
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.mcpserver import Context
from mcp.server.mcpserver.exceptions import ResourceError

# Who may read each resource. Replace this table with your database.
READERS = {"reports://sales": {"alice", "bob"}}


def can_read(uri: str) -> bool:
    token = get_access_token()
    return token is not None and token.subject in READERS.get(uri, ())


async def check_access(message: MCPMessage, call_next: SendNext) -> dict[str, Any] | None:
    if message.method == "notifications/resources/updated" and not can_read(message.params["uri"]):
        return None
    return await call_next(message)


mcp = MCPServer("Bookshop", middleware=[OutgoingMiddleware(check_access)])
sales: list[str] = []


@mcp.resource("reports://sales")
def sales_report() -> str:
    if not can_read("reports://sales"):
        raise ResourceError("You don't have access to this report.")
    return "\n".join(sales)


@mcp.tool()
async def record_sale(title: str, ctx: Context) -> str:
    """Record the sale of a book."""
    sales.append(title)
    await ctx.notify_resource_updated("reports://sales")
    return f"Sold {title}."
```

Set up [authorization](../py-run/authorization.md) with a token verifier that sets `subject` to the user's name, and Alice and Bob can both subscribe to the report. Remove Bob from `READERS` and only Alice is notified of the next sale.

- `check_access` receives each message the server sends before a request's result: subscription events, progress updates and custom notifications. `message.context` is that request's `ctx`.
- `call_next(message)` sends the notification. Returning without calling it drops the notification, and the stream stays open.
- `get_access_token()` returns the token that the subscriber opened the stream with. Its scopes may be out of date, so `can_read` looks up the user's current permissions.

### What you can do inside one

A `(ctx, call_next)` function can do four things. In increasing order of how much you should hesitate:

- **Observe.** Time it, count it, log it. The timing middleware above.
- **Refuse.** Raise an `MCPError` *instead of* calling `call_next(ctx)` and that one message is answered with a JSON-RPC error. The connection stays up; the next message goes through. The concurrency cap above. It is also how a server gates `subscriptions/listen` per caller: **[Deciding who may watch](../py-handlers/subscriptions.md#deciding-who-may-watch)** on the Subscriptions page walks through it.
- **Rewrite.** `ctx` is a dataclass: `await call_next(dataclasses.replace(ctx, params=...))` hands the rest of the chain different params than the client sent. To change `_meta`, pass `ctx.with_meta({key: value})` instead; a value of `None` removes the entry. Never rewrite `initialize`: the result the client gets back is built from your rewritten params, but the server commits its connection state from the original wire params. The two sides can finish the handshake disagreeing about what they negotiated.
- **Answer.** Return a result without calling `call_next(ctx)` and it goes to the client as your response. `call_next` hands you the finished wire form, and the pipeline never patches what you return, so the whole envelope is yours: on a 2026-era connection that includes the `serverInfo` `_meta` stamp, which the SDK adds to handler results but not to yours.

### The one middleware that ships on by default

One middleware is already on every server's list: the one that emits an OpenTelemetry span for every message. You don't append it, and most of the time you don't think about it. It is a no-op until you install an exporter, and it has its own page: **[OpenTelemetry](../py-run/opentelemetry.md)**.

### Recap

- A middleware is `async (ctx, call_next) -> result`, passed as `MCPServer(middleware=[...])` (or appended to `mcp.middleware`), and appended to `server.middleware` on the low-level `Server`.
- It wraps **every** inbound message that reaches the server (`server/discover`, `initialize`, requests, notifications, unknown methods) and runs outermost-first.
- Subclass `MethodMiddleware` to wrap one method with typed params and results.
- `ctx.request_id is None` is how you tell a notification from a request.
- Raise instead of calling `call_next` to refuse one message; the connection survives.
- `OutgoingMiddleware(fn)` wraps the messages a handler sends before its result.
- Middleware from extensions runs inside yours. **[Middleware order](./extension-points.md#middleware-order)** lists every step.
- The SDK's own OpenTelemetry tracing is a middleware too, already on the list. See **[OpenTelemetry](../py-run/opentelemetry.md)**.
- Middleware is provisional: it may change in a 2.x minor release.

That is everything that wraps a request. **[Authorization](../py-run/authorization.md)** is what decides whether the request gets to run at all.

## Notes

- Warning (introduction): The middleware list is marked **provisional** in the source: its signature and semantics may change in a 2.x minor release.
- Warning (section: Showing different tools to different users): To restrict the URIs a caller can read or the arguments they can pass, check them in the handler, because `MCPServer` decodes both after middleware runs. A hook that blocks `files://payroll.csv` still allows `files://payroll%2Ecsv`.
- Warning (section: Limiting the size of tool results): If you edit a result instead of replacing it, for example to redact email addresses, change both `content` and `structured_content`. The tool's output is in both.
- Check (section: What you can do inside one): `initialize` is one of the things middleware wraps, and it is the *only* hook you get for it. Try to take it over with `add_request_handler` and the SDK refuses:

  ```text
  ValueError: 'initialize' is handled by the server runner and cannot be overridden;
  use Server.middleware to observe or wrap initialization
  ```
- Warning (section: What you can do inside one): `initialize` is handled inline: the server reads no further inbound messages until your middleware chain returns. Awaiting a server-to-client request (`ctx.session.send_request(...)`, an elicitation) while handling `initialize` therefore **deadlocks the connection**: the response you are waiting for can never be read. Fire-and-forget notifications are fine.
- Info (section: The one middleware that ships on by default): If you have written ASGI middleware, you already know this shape. Starlette's `(scope, receive, send)` became `(ctx, call_next)`, and it runs *after* the transport, on the decoded message instead of the raw HTTP request. The two compose: Starlette middleware on `streamable_http_app()` sees HTTP; this sees MCP.
- Corrected from the official docs: the page names only Streamable HTTP for this limit. Evidence: `modern_on_notify` in [`server/runner.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/src/mcp/server/runner.py).
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/middleware.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/middleware/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/middleware/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/middleware/tutorial004.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/middleware/tutorial005.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/middleware/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [Client middleware](../py-client/middleware.md)
- [The low-level Server](./low-level-server.md)
- [Writing an extension](./writing-extensions.md)
- [Authorization](../py-run/authorization.md)
- [Caching hints](../py-client/caching.md)
