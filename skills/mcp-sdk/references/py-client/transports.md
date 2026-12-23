---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/transports.md
---

# Client transports

Every `Client` talks to its server over a **transport**: the thing that actually carries the messages.

You never configure one separately. `Client` takes a single positional argument and works the transport out from its type.

The *server* side of each (what `mcp.run()` does and what you deploy) is **[Running your server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/index.md)**.

## Signature / Usage

### Streamable HTTP

Pass a URL string and you get **Streamable HTTP**, the transport you deploy behind and the one to reach for first:

`client.py`:

```python
from mcp import Client


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.list_tools()
        print([tool.name for tool in result.tools])
```

That is the whole production client. `Client` wraps the URL in `streamable_http_client(...)` for you, on top of an `httpx2.AsyncClient` configured the way MCP needs: a 30-second timeout for connect/write/pool, and a 300-second read timeout because the server may hold a response stream open.

#### Bring your own `httpx2.AsyncClient`

For a token or OAuth, `Client(url, auth=...)` is enough: see **[OAuth](./oauth.md)**.

The moment you need your own headers, a cookie, a proxy, mTLS, or a different timeout, build the `httpx2.AsyncClient` yourself and hand it to `streamable_http_client`:

`client.py`:

```python
import httpx2

from mcp import Client
from mcp.client.streamable_http import streamable_http_client


async def main() -> None:
    async with httpx2.AsyncClient(
        headers={"Authorization": "Bearer ..."},
        timeout=httpx2.Timeout(30.0, read=300.0),
    ) as http_client:
        transport = streamable_http_client("http://localhost:8000/mcp", http_client=http_client)
        async with Client(transport) as client:
            result = await client.list_tools()
            print([tool.name for tool in result.tools])
```

Two things to notice:

- You own the `httpx2.AsyncClient`, so **you** enter and exit it. The SDK never closes a client it didn't create.
- `streamable_http_client(url, http_client=...)` returns a transport, and `Client(transport)` accepts it like anything else.

Keep the `timeout=`. It is the one the SDK's own client uses (30 seconds, 300 for reads); an `httpx2.AsyncClient` built without one gets `httpx2`'s 5-second default, and a tool call that runs longer than that fails with a read timeout.

One TLS note: `httpx2` verifies certificates against the operating system trust store (via [`truststore`](https://pypi.org/project/truststore/)), not a bundled CA list. In an environment with no usable system CA store (some minimal containers), set the standard `SSL_CERT_FILE`/`SSL_CERT_DIR` environment variables or pass an explicit `verify=ssl_context` to your `httpx2.AsyncClient` (background in [`httpx` and `httpx-sse` replaced by `httpx2`](../py-get-started/migration-1.md#httpx-and-httpx-sse-replaced-by-httpx2)).

#### Larger SSE events

Pass `max_sse_event_size` when a server sends a large tool result or notification in one SSE event:

`client.py`:

```python
from mcp import Client
from mcp.client.streamable_http import streamable_http_client


async def main() -> None:
    transport = streamable_http_client(
        "http://localhost:8000/mcp",
        max_sse_event_size=32 * 1024 * 1024,
    )
    async with Client(transport) as client:
        result = await client.list_tools()
        print([tool.name for tool in result.tools])
```

The default is 1 MiB per event, measured in bytes before the event is parsed. The limit applies to POST responses, the GET stream, and resumed streams. An oversized event in a POST response or resumed stream fails that request with an SSE error. On the background GET stream, the client logs the error at `DEBUG` and reconnects, but stops listening after two consecutive failures. Set `max_sse_event_size=None` to disable the cap when you trust the server and need larger events. JSON responses are unaffected. If you use `ClientSessionGroup`, set the same option on `StreamableHttpParameters`.

#### A different token for each user

When your application calls a server on behalf of many users, give each user their own `Client`. They can still share one **connection pool**, an `httpx2.AsyncHTTPTransport`:

`client.py`:

```python
import httpx2

from mcp import Client
from mcp.client.streamable_http import streamable_http_client


def client_for(token: str, pool: httpx2.AsyncHTTPTransport) -> Client:
    http_client = httpx2.AsyncClient(
        transport=pool,
        headers={"Authorization": f"Bearer {token}"},
        timeout=httpx2.Timeout(30.0, read=300.0),
    )
    return Client(streamable_http_client("http://localhost:8000/mcp", http_client=http_client))


async def main() -> None:
    async with httpx2.AsyncHTTPTransport(limits=httpx2.Limits(max_connections=None)) as pool:
        async with client_for("alice-token", pool) as alice:
            await alice.call_tool("search_books", {"query": "dune"})

        async with client_for("bob-token", pool) as bob:
            await bob.call_tool("search_books", {"query": "emma"})
```

Alice's requests carry her token and Bob's carry his. Each new `Client` costs a few extra requests, so keep it open while that user has calls to make. To get and refresh those tokens, see **[OAuth for many users](./oauth-many-users.md)**.

- Here `async with` goes on the **pool**, not on each `httpx2.AsyncClient`. Closing any `httpx2.AsyncClient` closes the shared pool, which interrupts every user's calls.
- `verify=`, `proxy=` and `limits=` go on the pool. With `transport=`, `httpx2` ignores `HTTP_PROXY` and `HTTPS_PROXY`, so pass `proxy=` yourself if you need one.
- A pre-2026 server can hold a connection open for every connected `Client`, so the example removes the pool's default limit of 100 connections.

#### Per-request headers

For a header whose value changes between calls, like a correlation ID, keep the value in a `ContextVar` and add it from a **request hook**:

`client.py`:

```python
from contextvars import ContextVar

import anyio
import httpx2

from mcp import Client
from mcp.client.streamable_http import streamable_http_client

correlation_id: ContextVar[str | None] = ContextVar("correlation_id", default=None)


async def add_correlation_id(request: httpx2.Request) -> None:
    if value := correlation_id.get():
        request.headers["X-Correlation-ID"] = value


async def handle_order(client: Client, order_id: str, title: str) -> None:
    correlation_id.set(order_id)
    await client.call_tool("search_books", {"query": title})


async def main() -> None:
    async with httpx2.AsyncClient(
        event_hooks={"request": [add_correlation_id]},
        timeout=httpx2.Timeout(30.0, read=300.0),
    ) as http_client:
        transport = streamable_http_client("http://localhost:8000/mcp", http_client=http_client)
        async with Client(transport) as client, anyio.create_task_group() as tg:
            tg.start_soon(handle_order, client, "order-1", "dune")
            tg.start_soon(handle_order, client, "order-2", "emma")
```

The hook sees the context variables of **the task that made the call**. Both orders share one `Client`, and each sends its own `X-Correlation-ID`. If your web framework already keeps a request ID in a `ContextVar`, read that one.

#### Redirects

The transport connects to the URL you gave it, and only that origin.

- A `307`/`308` redirect that stays on the same scheme, host and port is followed, and so is `http://` → `https://` on the same host. That covers the usual `/mcp` → `/mcp/` trailing-slash redirect.
- A redirect anywhere else is **not** followed. The call fails with:

    ```text
    MCPError: Redirect to https://other.example.com/mcp not followed; use that URL as the endpoint if it is the intended server
    ```

    If that URL is the server you meant, put it in your config. If it isn't, the server or a proxy in front of it is misconfigured.

This holds for any `httpx2.AsyncClient` you pass in: its `follow_redirects` setting is not consulted for MCP requests, in either direction. The SDK's OAuth providers apply the same rule to their own requests.

#### Ending the session

On protocol versions before `2026-07-28`, a server can keep a session for your client. Leaving the `async with` block ends it with a `DELETE` request.

That happens even when a cancel scope such as `anyio.fail_after()` interrupts the block. In that case, the client waits at most 5 seconds for the server to answer.

To skip the request and leave the session open, pass `terminate_on_close=False` to `streamable_http_client`.

### stdio

A **stdio** server is a subprocess. The client launches it, writes JSON-RPC to its stdin and reads JSON-RPC from its stdout. It is how a desktop host runs a server on your machine: a host *is* this code plus a UI, and **[Connect to a real host](../py-get-started/real-host.md)** is the same relationship seen from the host's side, as a config file.

Describe the process with `StdioServerParameters` and hand it to `Client`:

`client.py`:

```python
from mcp import Client, StdioServerParameters

server = StdioServerParameters(
    command="uv",
    args=["run", "server.py"],
    env={"BOOKSHOP_API_KEY": "secret"},
)


async def main() -> None:
    async with Client(server) as client:
        result = await client.list_tools()
        print([tool.name for tool in result.tools])
```

The child does not inherit your environment, only an allow-list of variables (see Notes).

Entering the block spawns the process. Leaving it shuts the subprocess down: close stdin, wait, kill if it lingers. You never clean it up yourself.

The child's stderr goes to yours. To send it somewhere else, build the transport yourself with `stdio_client` (from `mcp`) and pass that instead: `Client(stdio_client(server, errlog=log_file))`.

If a result contains bytes that aren't valid UTF-8, you get the replacement character (`U+FFFD`) in their place. To have that call raise an `MCPError` instead, set `encoding_error_handler="strict"` on the `StdioServerParameters`. If the server uses another encoding, set `encoding` to match.

On Windows, the allow-list holds system variables such as `PATH`, `SYSTEMROOT` and `PROGRAMDATA`. Windows variable names are case-insensitive, so a `Path` in `env=` replaces the whole inherited `PATH`.

### In memory

In a test there is nothing to deploy and nothing to launch. Pass the server object itself:

```python
from mcp import Client
from mcp.server import MCPServer

mcp = MCPServer("Bookshop")


@mcp.tool()
def search_books(query: str) -> str:
    """Search the catalog by title or author."""
    return f"Found 3 books matching {query!r}."


async def main() -> None:
    async with Client(mcp) as client:
        result = await client.call_tool("search_books", {"query": "dune"})
        print(result.structured_content)
```

No subprocess, no port, no bytes on a wire. The client and the server are two objects in the same process, and the call still goes through the real protocol layer: `search_books` is listed, validated and invoked exactly as it would be over HTTP. **[Testing](../py-get-started/testing.md)** builds the whole pattern around it.

The same form doubles as an embedding API: an application that constructs the server itself can call its tools without a network hop.

### SSE

`sse_client(url)`, from `mcp.client.sse`, is the HTTP transport that Streamable HTTP superseded. Wrap it the same way, `Client(sse_client("http://localhost:8000/sse"))`, to talk to a server that still speaks it, and don't build anything new on it.

Each message from the server arrives as one event, limited to 1 MiB by default. A larger one ends the session: the `async with` block exits with an `ExceptionGroup` holding an `httpx2.SSEError` that names the limit.

If you expect bigger results, pass `max_sse_event_size` (in bytes) to `sse_client`. For a server you trust, `None` removes the limit.

To change the limit in a `ClientSessionGroup`, open that connection yourself and add it with [`connect_with_session`](./session-groups.md#adding-and-removing-servers).

### The `Transport` protocol

To `Client`, all of the above are the same thing.

A **transport** is any async context manager that yields a `(read, write)` pair of message streams: formally, the `Transport` protocol in `mcp.client`. `Client` resolves its argument by type: a `str` becomes `streamable_http_client(url)`, a `StdioServerParameters` becomes `stdio_client(params)`, a server object connects in-process, and anything else is entered as a transport directly. That last rule is why `stdio_client(...)`, `streamable_http_client(...)` and `sse_client(...)` all drop into the same slot, and why you can write your own.

### Recap

- `Client("http://.../mcp")` (a URL) connects over Streamable HTTP, the production transport.
- `Client(url, auth=...)` adds authentication. Headers, proxies and timeouts belong on an `httpx2.AsyncClient` you pass to `streamable_http_client(url, http_client=...)`. There is no `headers=` keyword.
- Use `streamable_http_client(url, max_sse_event_size=...)` to change the byte limit for each SSE event.
- Each user gets their own `Client`, and they can share a connection pool. Use an `httpx2` request hook to set per-request headers.
- Redirects are followed only within the URL's own origin (a trailing-slash `307`/`308`), plus `http`→`https` on the same host. Anything else fails with `Redirect to … not followed`; configure the final URL.
- stdio is `Client(StdioServerParameters(...))`. Wrap it in `stdio_client(...)` yourself only to redirect the child's stderr.
- The subprocess gets an allow-listed environment, not yours; `env=` adds to it.
- `Client(mcp)` (the server object) connects in memory. Use it in tests, or to embed a server in the application that built it.
- A transport is anything you can `async with x as (read, write)`. `Client` hands anything that isn't a server object, a URL or `StdioServerParameters` straight to that protocol.
- Constructing a `Client` picks the transport. `async with` opens it.

Once the transport is open the two sides have to agree on a protocol version. You normally never think about it; when you do, **[Protocol versions](../py-get-started/protocol-versions.md)** is the page.

## Notes

- Check (section: Streamable HTTP): A `Client` you have constructed is **not** connected. Construction only picks the transport; `async with` is what opens it. Reach for the connection before entering and the SDK tells you so:

  ```text
  RuntimeError: Client must be used within an async context manager
  ```

  Nothing was resolved, fetched or spawned when you wrote `Client("http://...")`. That line is free.
- Warning (section: Larger SSE events): `streamable_http_client` used to take `headers=` and `timeout=` directly. It does not any more: its parameters are `url`, `http_client`, `terminate_on_close`, `max_sse_event_size`, and [`keep_open_on_network_error`](./overview.md#network-errors). Reach for `headers=` out of habit and you get:

  ```text
  TypeError: streamable_http_client() got an unexpected keyword argument 'headers'
  ```

  Headers, authentication, proxies, and timeouts live on the one `httpx2.AsyncClient` you pass in. `max_sse_event_size` applies to the MCP transport's SSE readers instead.
- Info (section: Larger SSE events): `httpx2` keeps the familiar `httpx` API, so if you know `httpx` you already know how to do auth, proxies, event hooks, retries and connection limits here. The SDK adds nothing on top and takes nothing away, except [redirect handling](#redirects). It is also where OAuth plugs in: `httpx2.AsyncClient(auth=BrowserAuth(...))`. That whole flow is **[OAuth](./oauth.md)**.
- Warning (section: A different token for each user): Don't swap tokens on one shared `Client`. It has one **[cache](./caching.md)**, and the cache doesn't look at headers: a resource read for Alice can be served to Bob.
- Tip (section: Per-request headers): If only the MCP server needs the value, you don't need a header. Pass `meta={"com.example/order": "order-1"}` to the call, and the handler finds it in `ctx.request_context.meta`. That works on every transport.
- Tip (section: Redirects): `Redirect to http://… not followed: it would downgrade this HTTPS endpoint to plain HTTP` means the server sits behind a TLS-terminating proxy it doesn't know about and is issuing `http://` redirects. That is fixed on the server (**[Deploy & scale](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/deploy.md#behind-a-tls-terminating-proxy)**), or by using the exact `https://…/` URL the message suggests.
- Warning (section: stdio): The child does **not** inherit your environment. It gets a minimal allow-list (`HOME`, `LOGNAME`, `PATH`, `SHELL`, `TERM` and `USER` on POSIX) so nothing sensitive leaks into a process you may not have written.

  A server that needs an API key won't find it there. Pass it explicitly with `env=`; those variables are merged on top of the allow-list. That is what `BOOKSHOP_API_KEY` is doing above.
- Corrected from the official docs: the page says only that the client retries the background GET stream. Evidence: `MAX_RECONNECTION_ATTEMPTS` in [`client/streamable_http.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/src/mcp/client/streamable_http.py).
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/client/transports.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_transports/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_transports/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_transports/tutorial005.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_transports/tutorial006.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_transports/tutorial007.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_transports/tutorial004.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/client_transports/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [OAuth](./oauth.md)
- [Migration Guide (1/3)](../py-get-started/migration-1.md)
- [OAuth for many users](./oauth-many-users.md)
- [Connect to a real host](../py-get-started/real-host.md)
- [Testing](../py-get-started/testing.md)
