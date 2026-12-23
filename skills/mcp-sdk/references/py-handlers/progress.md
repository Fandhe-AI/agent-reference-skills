---
source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/handlers/progress.md
---

# Progress

A tool that takes thirty seconds and says nothing for thirty seconds looks broken.

**Progress notifications** fix that. The tool reports how far along it is; the client decides what to draw with it: a bar, a spinner, a log line.

## Signature / Usage

### Report it from the tool

Take a **`Context`** parameter and call `report_progress`:

`server.py`:

```python
from mcp.server import MCPServer
from mcp.server.mcpserver import Context

mcp = MCPServer("Bookshop")


@mcp.tool()
async def import_catalog(urls: list[str], ctx: Context) -> str:
    """Import book records from a list of catalog URLs."""
    for done, url in enumerate(urls, start=1):
        await ctx.report_progress(done, total=len(urls), message=f"Imported {url}")
    return f"Imported {len(urls)} records."
```

Three arguments, and you decide what they mean:

- `progress`: how far you are. The spec requires it to **increase** with every report; never repeat a value or go backwards.
- `total`: how much there is in total, if you know. Optional.
- `message`: one human-readable line about *this* step. Optional.

`ctx` is injected because of its type hint and the model never sees it: `import_catalog`'s input schema has a single property, `urls`. **[The Context](./context.md)** page is all about that object; progress is one of the things it gives you.

### Listen for it from the client

The client opts in **per call**, by passing `progress_callback=` to `call_tool`:

`client.py`:

```python
import anyio
from mcp import Client


async def show(progress: float, total: float | None, message: str | None) -> None:
    print(f"{message} ({progress}/{total})")


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        result = await client.call_tool(
            "import_catalog",
            {"urls": ["https://example.com/a.json", "https://example.com/b.json"]},
            progress_callback=show,
        )
    print(result.structured_content)


anyio.run(main)
```

The callback is an `async` function taking exactly what the server reported: `progress`, `total`, `message`.

#### Try it

Serve `server.py` over HTTP, then run the client from a second terminal:

```console
uv run mcp run server.py --transport streamable-http
```

```console
python client.py
```

```text
Imported https://example.com/a.json (1.0/2.0)
Imported https://example.com/b.json (2.0/2.0)
{'result': 'Imported 2 records.'}
```

Every `await ctx.report_progress(...)` on the server became one call to `show` on the client, in order. Progress is not bundled into the result. It streams while the tool is still working.

#### Keep updates in order

The client doesn't wait for one callback to finish before it starts the next. If yours awaits something, like a database write, an older update can finish last and overwrite a newer one.

Use a lock to run the callbacks one at a time:

`client.py`:

```python
import anyio

from mcp import Client


async def save_status(status: str) -> None:
    await anyio.sleep(0.1)  # Stands in for a database write.
    print(status)


async def run_import(client: Client, urls: list[str]) -> None:
    lock = anyio.Lock()

    async def on_progress(progress: float, total: float | None, message: str | None) -> None:
        async with lock:
            await save_status(f"{progress}/{total}")

    await client.call_tool("import_catalog", {"urls": urls}, progress_callback=on_progress)
    async with lock:
        await save_status("Done")


async def main() -> None:
    async with Client("http://localhost:8000/mcp") as client:
        await run_import(client, ["https://example.com/a.json", "https://example.com/b.json"])


if __name__ == "__main__":
    anyio.run(main)
```

- Take the lock before you await anything else in the callback. Updates then run in the order they arrived.
- Take it again after `call_tool` to wait for the remaining updates, so `Done` is saved last.

### When you don't know the total

`total` is for when you know the denominator. Often you don't: you're draining a feed, walking a cursor, downloading something with no length header.

Leave it out:

`server.py`:

```python
from collections.abc import AsyncIterator

from mcp.server import MCPServer
from mcp.server.mcpserver import Context

mcp = MCPServer("Bookshop")


async def fetch_records(feed_url: str) -> AsyncIterator[str]:
    for title in ("Dune", "Neuromancer", "Hyperion"):
        yield f"{feed_url}#{title}"


@mcp.tool()
async def import_feed(feed_url: str, ctx: Context) -> str:
    """Import every record a catalog feed yields."""
    imported = 0
    async for record in fetch_records(feed_url):
        imported += 1
        await ctx.report_progress(imported, message=f"Imported {record}")
    return f"Imported {imported} records."
```

The callback receives `total=None`. A client can still show *activity* ("3 imported so far...") but it can't show a percentage. Don't invent a total to get a prettier bar.

### Recap

- `await ctx.report_progress(progress, total=None, message=None)` from any tool that takes a `Context`.
- The client passes `progress_callback=` to `call_tool`: per call, never on the `Client`.
- The callback is `async (progress, total, message) -> None` and fires while the tool is still running.
- No callback on the call means `report_progress` does nothing. Report unconditionally.
- Omit `total` when you don't know it; the callback gets `None`.

Progress is for a client that is still waiting. What your tool sees when the client stops waiting is **[Cancellation](./cancellation.md)**.

## Notes

- Info (section: Listen for it from the client): `progress_callback` is the same parameter whatever you handed `Client`: a URL as here, a `StdioServerParameters`, or the server object in a test. Mind the timing over a real transport, though. Each notification is delivered on its own, beside the response, so slow callbacks can [overlap](#keep-updates-in-order) and still be running after `call_tool` has returned. Only the in-process test connection runs the callback inline and guarantees every report lands first.
- Warning (section: Try it): `progress_callback` belongs to the **call**, not the `Client`. There is no constructor argument for it, because different calls want different callbacks: one drives a download bar, the next one a log line.
- Check (section: Try it): Now delete `progress_callback=show` and run it again:

  ```text
  {'result': 'Imported 2 records.'}
  ```

  No error, no warning, same result. `report_progress` is a **no-op when the caller didn't ask for progress**, so you report unconditionally and never have to wonder whether anyone is listening.
- Tip (section: When you don't know the total): `progress` doesn't have to count anything in particular. Bytes, rows, pages: pick the unit the user would recognise, and only promise a `total` you can keep.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/handlers/progress.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/progress/tutorial001.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/progress/tutorial003.py (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs_src/progress/tutorial002.py (pinned to v2.4.1, retrieved 2026-12-23)

## Related

- [The Context](./context.md)
- [Cancellation](./cancellation.md)
