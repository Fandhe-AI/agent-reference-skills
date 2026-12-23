---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/middleware.md
---

# Client middleware

A **client middleware** is an async function that wraps the requests and notifications your `Client` sends. Use one to log, approve or retry every call, including the calls that an agent framework makes with your client.

It works on MCP messages, so it is the same on every transport. To set HTTP headers, see **[Client transports](./transports.md#bring-your-own-httpx2asyncclient)**. For servers, see **[Middleware](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/middleware.md)**.

## Signature / Usage

### Sending a conversation ID with every request

Say you want your server's logs to show which conversation each request came from. Instead of passing `meta=` to every call, add the ID in a middleware:

`client.py`:

```python
from contextvars import ContextVar
from typing import Any

import anyio

from mcp import Client
from mcp.client import MCPMessage, SendNext

conversation_id: ContextVar[str | None] = ContextVar("conversation_id", default=None)


async def add_conversation_id(message: MCPMessage, call_next: SendNext) -> dict[str, Any]:
    meta = {"com.example/conversationId": conversation_id.get()}
    return await call_next(message.with_meta(meta))


async def main() -> None:
    async with Client("http://localhost:8000/mcp", middleware=[add_conversation_id]) as client:
        conversation_id.set("chat-42")
        await client.list_tools()
        await client.call_tool("search_books", {"query": "dune"})


if __name__ == "__main__":
    anyio.run(main)
```

- `message.with_meta(...)` returns a copy of the message with those `_meta` entries set. A tool on the server reads them from `ctx.request_context.meta`.
- `call_next(message)` sends the message and returns the result as a `dict`. If the server responds with an error, `call_next` raises `MCPError`.
- Middleware sees the context variables of the task that made the call, so concurrent conversations each send their own ID.

A value of `None` removes an entry. That also works for entries the SDK adds, such as a `traceparent` that you don't want to send to a third-party server.

### Asking the user before a tool runs

When a model chooses which tools to call, the user should be able to say no. This middleware lets searches through and asks about every other tool:

`client.py`:

```python
from typing import Any

import anyio
import anyio.to_thread

from mcp import Client
from mcp.client import MCPMessage, SendNext
from mcp.types import CallToolResult, TextContent

ALWAYS_ALLOWED = {"search_books"}
terminal = anyio.Lock()


async def confirm(question: str) -> bool:
    async with terminal:  # Ask one question at a time when calls run concurrently.
        return await anyio.to_thread.run_sync(input, f"{question} [y/N] ") == "y"


async def ask_first(message: MCPMessage, call_next: SendNext) -> dict[str, Any] | CallToolResult:
    if message.method == "tools/call":
        name, arguments = message.params["name"], message.params.get("arguments", {})
        if name not in ALWAYS_ALLOWED and not await confirm(f"Run {name!r} with {arguments}?"):
            reason = TextContent(text="The user declined this tool call.")
            return CallToolResult(content=[reason], is_error=True)
    return await call_next(message)


async def main() -> None:
    async with Client("http://localhost:8000/mcp", middleware=[ask_first]) as client:
        await client.call_tool("search_books", {"query": "dune"})
        await client.call_tool("order_book", {"title": "Dune"})


if __name__ == "__main__":
    anyio.run(main)
```

```text
Run 'order_book' with {'title': 'Dune'}? [y/N]
```

- `message` has the `method` and the `params`, with field names as they are on the wire.
- If the user declines, `ask_first` doesn't call `call_next`, so the server never receives the request. `call_tool` returns the error result, which tells the model what happened.
- To let the user edit the arguments, pass `dataclasses.replace(message, params=...)` to `call_next`.
- Each round of a [multi-round-trip request](../py-handlers/multi-round-trip.md) goes through middleware, so the user is asked once per round.

### Retrying after a network error

Over Streamable HTTP, a request can fail because the connection was dropped or refused. To send it again, call `call_next` again:

`client.py`:

```python
from typing import Any

import anyio

from mcp import Client, ConnectionClosedError
from mcp.client import MCPMessage, SendNext

READ_ONLY_TOOLS = {"search_books"}
RETRY_DELAYS = [0.5, 1, 2]


def is_read_only(message: MCPMessage) -> bool:
    if message.method == "tools/call":
        return message.params["name"] in READ_ONLY_TOOLS
    return message.method in {"server/discover", "tools/list", "resources/list", "resources/read"}


async def retry(message: MCPMessage, call_next: SendNext) -> dict[str, Any]:
    if is_read_only(message):
        for seconds in RETRY_DELAYS:
            try:
                return await call_next(message)
            except ConnectionClosedError:
                await anyio.sleep(seconds)
    return await call_next(message)


async def main() -> None:
    url = "http://localhost:8000/mcp"
    async with Client(url, middleware=[retry], keep_open_on_network_error=True) as client:
        result = await client.call_tool("search_books", {"query": "dune"})
        print(result.structured_content)


if __name__ == "__main__":
    anyio.run(main)
```

- Pass [`keep_open_on_network_error=True`](./overview.md#network-errors). Without it, a network error can close the whole client before the middleware gets to retry.
- Retry only requests that are safe to repeat. The server may have run the tool before the connection dropped, so retrying `order_book` could order two books.
- Don't retry `subscriptions/listen`, because the subscriber wouldn't know that it missed events.

The first middleware in the list is the outermost: it sees the request first and the result last. With `middleware=[ask_first, retry]`, a retry doesn't ask the user again. **[Middleware order](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/extension-points.md#middleware-order)** lists every step.

### Caching

A call served from the **[cache](./caching.md)** runs no middleware. So the cache is off by default if you or an extension add any middleware.

To turn the cache on, pass `cache=CacheConfig()`. That is safe with `retry`, but not with a middleware that makes identical calls return different results. If one adds the current user, for example, one user can get another user's cached result.

### Filtering notifications from the server

To read the notifications your client *receives*, use a **[callback](./callbacks.md)**. To change or drop them before any callback, subscription or the cache sees them, add `NotificationFilter(fn)` to the `middleware` list.

`fn` is a plain `def` that takes the `message`. Return the message, or a changed copy, to deliver it. Return `None` to drop it.

### Recap

- A client middleware is `async (message, call_next) -> result`, passed as `Client(middleware=[...])`.
- `message.with_meta(...)` adds, changes and removes `_meta` entries.
- Return your own result to stop a request from being sent. Call `call_next` again to retry one.
- A client with middleware caches only if you pass a `CacheConfig`.
- `NotificationFilter(fn)` changes or drops notifications from the server.

## Notes

- Warning (introduction): Middleware is **provisional**: it may change in a 2.x minor release.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/middleware.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_middleware/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_middleware/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_middleware/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [Client transports](./transports.md)
- [Middleware](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/middleware.md)
- [Multi-round-trip requests](../py-handlers/multi-round-trip.md)
- [The Client](./overview.md)
- [Extension points](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/advanced/extension-points.md)
