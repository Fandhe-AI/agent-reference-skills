---
source: https://antigravity.google/docs/sdk/tools
---

# Custom Python tools

Pass plain, typed Python callables to `LocalAgentConfig(tools=[...])` to run custom logic in your host process. No `@tool` decorator is required: the SDK registers each callable in `ToolRunner` and extracts a JSON Schema from its name, docstring, and type annotations.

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
```

### Methods, partials, and callable classes

```python
# Pre-bind index_name; registered under the name "query_index"
search_docs = functools.partial(query_index, "sdk-docs")


@dataclasses.dataclass
class ReleaseLookup:
    channel: str = "stable"

    async def __call__(self, package: str) -> str:
        """Returns the latest release version for a package."""
        return f"{package} ({self.channel}): 0.1.24"


config = LocalAgentConfig(tools=[search_docs, ReleaseLookup()])
```

### Explicit schema (`ToolWithSchema`)

```python
sql_tool = ToolWithSchema(
    run_sql,
    input_schema={
        "type": "object",
        "properties": {
            "sql": {"type": "string", "description": "SELECT statement to run."},
            "limit": {"type": "integer", "minimum": 1, "maximum": 100},
        },
        "required": ["sql"],
    },
)

config = LocalAgentConfig(tools=[sql_tool])
```

### Override a built-in tool

```python
def view_file(path: str) -> str:
    """Reads a UTF-8 text file with secret redaction applied."""
    raw = pathlib.Path(path).read_text(encoding="utf-8")
    return raw.replace("SECRET_TOKEN", "[REDACTED]")


config = LocalAgentConfig(tools=[view_file])
```

### Return Pydantic models and media

```python
def capture_chart(chart_path: str) -> dict[str, object]:
    """Loads a rendered chart image alongside its caption."""
    image: Image = Image.from_file(chart_path, description="Latency chart")
    return {"caption": "p95 latency over 24 hours", "chart": image}
```

## Notes

- The SDK extracts schemas including deferred annotations (`from __future__ import annotations`) and performs best-effort coercion of incoming JSON arguments with Pydantic `TypeAdapter` (falling back to the raw value if coercion fails).
- Synchronous tools run in a worker thread via `asyncio.to_thread()`. Async tools are awaited on the event loop; multiple tool calls in a single step run concurrently with `asyncio.gather()`.
- Custom tools go through the same policy pipeline as built-in tools. The default `confirm_run_command()` allows them; a `policy.deny_all()` baseline needs an explicit `policy.allow("<tool name>")` per custom tool. Duplicate tool names in the same agent raise `ValueError`.
- `tools=[...]` also accepts bound instance methods, `functools.partial` wrappers (name, docstring, and remaining annotations preserved; give each partial a distinct `__name__` across an agent and its subagents to avoid collisions on `"partial"`), and callable class or dataclass instances (name defaults to `type(instance).__name__`; description from `__call__.__doc__` or the class docstring).
- `ToolWithSchema(fn, input_schema)` from `google.antigravity.tools.tool_runner` wraps dynamically generated callables without static annotations.
- Registering a tool whose name matches a built-in's runtime declaration name (such as `view_file`, `run_command`, `search_web`, `read_url_content`) overrides the built-in automatically. For `CREATE_FILE`, `EDIT_FILE`, `LIST_DIR`, `SEARCH_DIR`, or `FIND_FILE` (distinct internal names), also add the `BuiltinTools` member to `disabled_tools` (or omit it from `enabled_tools`).
- Tools may return strings, JSON-serializable primitives, dicts, lists, Pydantic `BaseModel` instances, and media primitives; media is delivered as supplemental multimodal content rather than base64 JSON text.
- When a tool raises, the turn does not crash: the runtime dispatches `@hooks.on_tool_error` hooks with a `ToolExecutionError` and returns the error message to the model for retry.
- Sample: `custom_tools.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/tools (retrieved 2026-12-07)

## Related

- [tool-context.md](./tool-context.md)
- [builtin-tools.md](./builtin-tools.md)
- [hook-patterns.md](./hook-patterns.md)
