---
source: https://antigravity.google/docs/sdk/tools
---

# SDK Custom Python Tools

Register typed sync and async Python functions as tools through `LocalAgentConfig(tools=[...])`.

## Signature / Usage

```python
from typing import Literal
import pydantic
from google.antigravity import Agent, LocalAgentConfig


class SearchFilter(pydantic.BaseModel):
    status: Literal["open", "closed"] = "open"
    limit: int = 10


def format_ticket_id(project: str, number: int) -> str:
    """Formats a canonical ticket identifier.

    Args:
        project: Short uppercase project key, such as "SDK".
        number: Positive ticket number.
    """
    return f"{project.upper()}-{number}"


async def search_tickets(query: str, filters: SearchFilter) -> list[dict]:
    """Searches project tickets matching a query and status filter.

    Args:
        query: Keywords to match against ticket titles.
        filters: Status and result-count filters.
    """
    return [
        {"id": "SDK-42", "title": query, "status": filters.status}
    ][: filters.limit]


config = LocalAgentConfig(tools=[format_ticket_id, search_tickets])

async with Agent(config) as agent:
    response = await agent.chat(
        "Find up to 5 open tickets about retries and format ticket 42 in project sdk."
    )
    print(await response.text())
```

## Notes

- No `@tool` decorator is needed; the SDK extracts a JSON Schema from the name, docstring, and type annotations.
- Synchronous tools run in a worker thread; asynchronous tools are awaited on the event loop.
- Custom tools go through the same policy pipeline as built-in tools; duplicate tool names in one agent raise `ValueError`.
- The snippet uses top-level `async with` exactly as in the source; wrap it in `asyncio.run(main())` to run it as a script.
- Source: https://antigravity.google/docs/sdk/tools (retrieved 2026-12-07)

## Related

- [Custom tools reference](../references/sdk/custom-tools.md)
- [Tool context](../references/sdk/tool-context.md)
- [Built-in tools](../references/sdk/builtin-tools.md)
