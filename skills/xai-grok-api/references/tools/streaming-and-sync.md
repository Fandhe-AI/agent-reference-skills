---
source: https://docs.grok.com/developers/tools/streaming-and-sync
---

# Streaming and Synchronous Requests

Agentic requests run in streaming mode (recommended) or synchronous mode; this page also lists how to opt in to server-side tool outputs.

## Signature / Usage

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import code_execution, web_search, x_search

client = Client(api_key=os.getenv("XAI_API_KEY"))
chat = client.chat.create(
    model="grok-4.7",
    tools=[
        web_search(),
        x_search(),
        code_execution(),
    ],
    include=["verbose_streaming"],
)

chat.append(user("What are the latest updates from SpaceXSI?"))

is_thinking = True
for response, chunk in chat.stream():
    # View server-side tool calls in real-time
    for tool_call in chunk.tool_calls:
        print(f"\nCalling tool: {tool_call.function.name}")
    if response.usage.reasoning_tokens and is_thinking:
        print(f"\rThinking... ({response.usage.reasoning_tokens} tokens)", end="", flush=True)
    if chunk.content and is_thinking:
        print("\n\nFinal Response:")
        is_thinking = False
    if chunk.content and not is_thinking:
        print(chunk.content, end="", flush=True)

print("\nCitations:", response.citations)
```

Synchronous:

```python
# Get the final response in one go once it's ready
response = chat.sample()

print("Final Response:")
print(response.content)
```

Opting in to tool outputs:

```python
chat = client.chat.create(
    model="grok-4.7",
    tools=[
        code_execution(),
    ],
    include=["code_execution_call_output"],
)
```

## Options / Props

### `include` values (xAI SDK)

| Tool | Value for `include` field |
| --- | --- |
| `"web_search"` | `"web_search_call_output"` |
| `"x_search"` | `"x_search_call_output"` |
| `"code_execution"` | `"code_execution_call_output"` |
| `"collections_search"` | `"collections_search_call_output"` |
| `"attachment_search"` | `"attachment_search_call_output"` |
| `"mcp"` | `"mcp_call_output"` |

### `include` values (Responses API)

| Tool | Responses API tool name | Value for `include` field |
| --- | --- | --- |
| `"web_search"` | `"web_search"` | `"web_search_call.action.sources"` |
| `"code_execution"` | `"code_interpreter"` | `"code_interpreter_call.outputs"` |
| `"collections_search"` | `"file_search"` | `"file_search_call.results"` |
| `"mcp"` | `"mcp"` | Always returned in Responses API |
| `"x_search"` | `"x_search"` | Not returned in Responses API |
| `"attachment_search"` | Added when you attach files | Not returned in Responses API |

## Notes

- Streaming gives real-time observability of tool calls, immediate feedback on long-running requests, and reasoning token counts.
- Synchronous requests wait for the entire agentic process to finish; simpler but less visibility into intermediate steps.
- Responses API usage works in both streaming and non-streaming modes; in the xAI SDK, `store_messages=True` enables the Responses API and `response.id` can continue the conversation.
- By default, server-side tool call outputs are not returned since they can be large.
- In the Responses API, X Search and attachment search calls appear as `custom_tool_call` items with the tool's name and input, but not its output.
- Source: https://docs.grok.com/developers/tools/streaming-and-sync (retrieved 2026-12-07)

## Related

- [Tool usage details](https://docs.grok.com/developers/tools/tool-usage-details)
- [Citations](./citations.md)
