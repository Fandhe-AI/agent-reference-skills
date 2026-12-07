---
source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech#using-tools-with-grok-speech-to-speech-api
---

# Speech to Speech: tools

Configure tools for the voice agent in `session.update`. Available types: Collections Search (`file_search`), Web Search (`web_search`), X Search (`x_search`), Remote MCP tools (`mcp`), and custom `function` tools.

## Signature / Usage

Collections search:

```python
COLLECTION_ID = "your-collection-id"  # Replace with your collection ID

session_config = {
    "type": "session.update",
    "session": {
        ...
        "tools": [
            {
                "type": "file_search",
                "vector_store_ids": [COLLECTION_ID],
                "max_num_results": 10,
            },
        ],
    },
}
```

Web search and X search:

```python
session_config = {
    "type": "session.update",
    "session": {
        ...
        "tools": [
            {
                "type": "web_search",
                "allowed_domains": ["x.ai", "docs.x.ai"],
                "location": {"country": "US", "city": "San Francisco"},
            },
            {
                "type": "x_search",
                "allowed_x_handles": ["xai"],
                "from_date": "2025-01-01",
                "to_date": "2025-06-01",
            },
        ],
    },
}
```

Remote MCP:

```python
session_config = {
    "type": "session.update",
    "session": {
        ...
        "tools": [
            {
                "type": "mcp",
                "server_url": "https://mcp.example.com/mcp",
                "server_label": "my-tools",
            },
        ],
    },
}
```

Advanced MCP configuration:

```python
session_config = {
    "type": "session.update",
    "session": {
        ...
        "tools": [
            {
                "type": "mcp",
                "server_url": "https://mcp.example.com/mcp",
                "server_label": "my-tools",
                "server_description": "Custom business tools for order management",
                "allowed_tools": ["lookup_order", "check_inventory"],
                "authorization": "Bearer your-token-here",
                "headers": {
                    "X-Custom-Header": "value"
                },
            },
        ],
    },
}
```

Custom function tool:

```python
session_config = {
    "type": "session.update",
    "session": {
        ...
        "tools": [
            {
                "type": "function",
                "name": "generate_random_number",
                "description": "Generate a random number between min and max values",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "min": {
                            "type": "number",
                            "description": "Minimum value (inclusive)",
                        },
                        "max": {
                            "type": "number",
                            "description": "Maximum value (inclusive)",
                        },
                    },
                    "required": ["min", "max"],
                },
            },
        ],
    },
}
```

Handling function call responses:

Adapted (not in the official docs): `handle_function_call` no longer sends `response.create` after each output; it answers unknown function names with an error `function_call_output`, and `on_message` sends a single `response.create` on `response.done` once every call of that response has an output.

```python
import json
import websockets

# Define your function implementations
def get_weather(location: str, units: str = "celsius"):
    """Get current weather for a location"""
    # In production, call a real weather API
    return {
        "location": location,
        "temperature": 22,
        "units": units,
        "condition": "Sunny",
        "humidity": 45
    }

def book_appointment(date: str, time: str, service: str):
    """Book an appointment"""
    # In production, interact with your booking system
    import random
    confirmation = f"CONF{random.randint(1000, 9999)}"
    return {
        "status": "confirmed",
        "confirmation_code": confirmation,
        "date": date,
        "time": time,
        "service": service
    }

# Map function names to implementations
FUNCTION_HANDLERS = {
    "get_weather": get_weather,
    "book_appointment": book_appointment
}

async def handle_function_call(ws, event):
    """Handle function call from the voice agent"""
    function_name = event["name"]
    call_id = event["call_id"]
    arguments = json.loads(event["arguments"])

    print(f"Function called: {function_name} with args: {arguments}")

    # Execute the function
    if function_name in FUNCTION_HANDLERS:
        result = FUNCTION_HANDLERS[function_name](**arguments)
    else:
        print(f"Unknown function: {function_name}")
        result = {"error": f"Unknown function: {function_name}"}

    # Send result back to agent
    await ws.send(json.dumps({
        "type": "conversation.item.create",
        "item": {
            "type": "function_call_output",
            "call_id": call_id,
            "output": json.dumps(result)
        }
    }))

outputs_sent = False

# In your WebSocket message handler
async def on_message(ws, message):
    global outputs_sent
    event = json.loads(message)

    # Listen for function calls
    if event["type"] == "response.function_call_arguments.done":
        await handle_function_call(ws, event)
        outputs_sent = True
    elif event["type"] == "response.done" and outputs_sent:
        # Request agent to continue with the result
        outputs_sent = False
        await ws.send(json.dumps({
            "type": "response.create"
        }))
    elif event["type"] == "response.output_audio.delta":
        # Handle audio response
        pass
```

## Options / Props

### Web search parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `allowed_domains` | No | Only include results from these domains (no protocol or path, e.g. `example.com`). Max 5. Mutually exclusive with `excluded_domains` — do not set both on the same tool. |
| `excluded_domains` | No | Exclude results from these domains. Max 5. Mutually exclusive with `allowed_domains` — do not set both on the same tool. |
| `enable_image_understanding` | No | Let the agent view images found during web search. |
| `location` | No | Bias results by location: `country` (ISO 3166-1 alpha-2 or full name), `city`, `region`, `timezone` (IANA, e.g. `America/Los_Angeles`). Also accepted under the text-API name `user_location`. |

### X search parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `allowed_x_handles` | No | Only include posts from these X handles (without `@`). Max 20. Mutually exclusive with `excluded_x_handles` — do not set both on the same tool. |
| `excluded_x_handles` | No | Exclude posts from these X handles. Max 20. Mutually exclusive with `allowed_x_handles` — do not set both on the same tool. |
| `from_date` | No | Only consider posts from this date, ISO-8601 `YYYY-MM-DD`. Must not be later than `to_date`. |
| `to_date` | No | Only consider posts up to this date, ISO-8601 `YYYY-MM-DD`. |
| `enable_image_understanding` | No | Let the agent view images in posts. |
| `enable_video_understanding` | No | Let the agent view videos in posts. |

### MCP tool parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `server_url` | Yes | The URL of the MCP server. Only Streaming HTTP and SSE transports are supported. |
| `server_label` | Yes | A label to identify the server (used for tool call prefixing). |
| `server_description` | No | A description of what the server provides. |
| `allowed_tools` | No | List of specific tool names to allow. If omitted, all tools from the server are available. |
| `authorization` | No | A token set in the `Authorization` header on requests to the MCP server. |
| `headers` | No | Additional headers to include in requests to the MCP server. |

### Function call events

| Event | Direction | Description |
|-------|-----------|-------------|
| `response.function_call_arguments.done` | Server → Client | Function call triggered with complete arguments |
| `conversation.item.create` (function\_call\_output) | Client → Server | Send function execution result back |
| `response.create` | Client → Server | Request agent to continue processing |

## Notes

- Collections: create a collection first using the Collections API.
- Web search and X search run server-side; enable them by listing them in `session.tools`, optionally with the same filtering parameters as the text-API Web Search and X Search tools. An invalid configuration (too many entries, `allowed_*` and `excluded_*` set together, or a malformed/inverted date window) is rejected with an `error` event; the session stays connected and its previous configuration remains in effect.
- MCP tools are server-side: xAI manages the MCP connection and tool execution, so no client handling of tool call responses is needed. Multiple MCP servers can be configured at once. This MCP use is the xAI voice agent consuming remote MCP servers; it is not Claude Code's MCP configuration (anthropic-claude-code-extend) nor the OpenAI Agents SDK MCP (openai-agents). The official page also shows a two-server example (deepwiki plus custom tools) and a combined-tools session.
- Server-side tools (web search, X search, collections, MCP) are executed automatically; only custom `function` tools require client-side handling.
- Function call flow: the agent emits `response.function_call_arguments.done`; your code executes the function; send `conversation.item.create` with `function_call_output`; then `response.create` to continue.
- Parallel tool calling: the model may emit multiple `response.function_call_arguments.done` events before any audio. Resolve all calls and send a `function_call_output` for each, and only then send a single `response.create`; sending it early makes the model respond without the full tool context.
- Adapted from the official docs: the source's handler sends `response.create` right after each `function_call_output`, which contradicts the same page's parallel tool calling rule (send a single `response.create` only after all outputs); the example above sends one `response.create` on `response.done`, which the API reference describes as sent after all audio and transcript deltas and ready for the client to add a new conversation item (https://docs.grok.com/developers/rest-api-reference/inference/voice, retrieved 2026-12-07), and the guide's "Avoid audio overlap during tool calls" section says the function call events arrive alongside `response.done`. Unknown function names get an error output so no call is left unanswered.
- Source: https://docs.grok.com/developers/model-capabilities/audio/speech-to-speech (retrieved 2026-12-07)

## Related

- [Speech to speech](./speech-to-speech.md)
- [Speech to speech: prompting guide](./speech-to-speech-prompting-guide.md)
