---
source: https://aistudio.google.com/docs/tool-retrieval
---

# Tool retrieval

Preview (`v1beta`, Interactions API only). Gemini searches the declared tool library and loads only the schemas it needs; tools marked `defer_loading: true` are withheld from the initial context.

## Signature / Usage

Server-side retrieval (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

tools = [
    {"type": "tool_search"},
    {
        "type": "function",
        "name": "convert_currency",
        "description": "Convert an amount from one currency to another.",
        "defer_loading": True,
        "parameters": {
            "type": "object",
            "properties": {
                "amount": {"type": "number"},
                "from_currency": {"type": "string"},
                "to_currency": {"type": "string"},
            },
            "required": ["amount", "from_currency", "to_currency"],
        },
    },
    {
        "type": "function",
        "name": "get_exchange_rate_history",
        "description": "Return historical exchange rates for a currency pair.",
        "defer_loading": True,
        "parameters": {
            "type": "object",
            "properties": {
                "pair": {"type": "string"},
                "days": {"type": "integer"},
            },
            "required": ["pair", "days"],
        },
    },
]

interaction = client.interactions.create(
    model="gemini-helium",
    input="Convert 100 USD to EUR.",
    tools=tools,
)

for step in interaction.steps:
    print(step.type, getattr(step, "name", ""))
```

## Options / Props

| Field | Applies to | Behavior |
|-------|------------|----------|
| `execution` | `tool_search` | `"server"` (default) or `"client"`. |
| `name`, `description`, `parameters` | Client-side `tool_search` | Required for `execution: "client"` (`parameters` optional). Don't set these on a server-side `tool_search`. |
| `defer_loading` | `function`, `mcp_server` | Withholds the full parameter schema until retrieved. Requires a server-side `tool_search`. |
| `short_description` | Deferred `function` | Optional compact summary shown to the model during retrieval instead of the full `description`. Valid only when `defer_loading: true`. |

## Notes

- One `tool_search` entry per request. Server-side and client-side retrieval can't be combined in the same request.
- The API doesn't persist tool declarations across turns: send the full `tools` array (including `tool_search`, deferred and loaded tools) on every request.
- Stateless requests must replay all `tool_search_call` and `tool_search_result` steps unchanged, with `signature` intact.
- Keep frequently used tools and tools named in system instructions loaded. Loaded tools can't be unloaded.
- Supported models: `gemini-4-carbon`, `gemini-4-neon`, `gemini-helium`, `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.6-flash`. `generateContent` doesn't support tool retrieval.
- Source: https://aistudio.google.com/docs/tool-retrieval (fetched 2026-12-23)

## Related

- [Function calling](./function-calling.md)
- [Mid-conversation system instructions](../interactions-core/mid-conversation-instructions.md)
