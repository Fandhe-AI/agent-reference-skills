---
source: https://docs.grok.com/developers/tools/advanced-usage
---

# Mixing Server-Side and Client-Side Tools

Combine server-side agentic tools (web search, code execution) with your own client-side function tools in one request loop.

## Signature / Usage

```python
import os
import json

from xai_sdk import Client
from xai_sdk.chat import user, tool, tool_result
from xai_sdk.tools import web_search, get_tool_call_type

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Define client-side tool
def get_weather(city: str) -> str:
    """Get the weather for a given city."""
    # In a real app, this would query your database
    return f"The weather in {city} is sunny."

# Tools array with both server-side and client-side tools
tools = [
    web_search(),
    tool(
        name="get_weather",
        description="Get the weather for a given city.",
        parameters={
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The name of the city",
                }
            },
            "required": ["city"]
        },
    ),
]

model = "grok-4.7"
```

Tool loop continued with `previous_response_id`:

```python
# Create chat with both server-side and client-side tools
chat = client.chat.create(
    model=model,
    tools=tools,
    store_messages=True,
)
chat.append(
    user(
        "What is the weather in the base city of the team that won the "
        "2025 NBA championship?"
    )
)

while True:
    client_side_tool_calls = []
    for response, chunk in chat.stream():
        for tool_call in chunk.tool_calls:
            if get_tool_call_type(tool_call) == "client_side_tool":
                client_side_tool_calls.append(tool_call)
            else:
                print(
                    f"Server-side tool call: {tool_call.function.name} "
                    f"with arguments: {tool_call.function.arguments}"
                )

    if not client_side_tool_calls:
        break

    chat = client.chat.create(
        model=model,
        tools=tools,
        store_messages=True,
        previous_response_id=response.id,
    )

    for tool_call in client_side_tool_calls:
        print(
            f"Client-side tool call: {tool_call.function.name} "
            f"with arguments: {tool_call.function.arguments}"
        )
        args = json.loads(tool_call.function.arguments)
        result = get_weather(args["city"])
        chat.append(tool_result(result))

print(f"Final response: {response.content}")
```

## Notes

- SpaceXSI executes server-side tools automatically; when the model calls a client-side tool, execution pauses and the tool calls are returned to you. Execute them, append the results, and repeat until the final response has no client-side tool calls.
- `max_turns` only limits assistant/server-side tool turns within a single request. Each client-side tool call is a checkpoint: the follow-up request starts with a fresh `max_turns` count (for example `max_turns=5` allows up to 5 server-side turns again after you supply the client-side result).
- With the xAI SDK, use `xai_sdk.tools.get_tool_call_type` on each entry of `response.tool_calls`. With the OpenAI SDK, check `type` of `response.output` items (`function_call` is client-side; `web_search_call`, `custom_tool_call` (X search), `code_interpreter_call`, `file_search_call`, `mcp_call` are server-side).
- The official page also shows the alternative of continuing with encrypted content (`use_encrypted_content=True`, then `chat.append(response)`) and the OpenAI SDK equivalents (`previous_response_id` or `include=["reasoning.encrypted_content"]`); see the Source page.
- Advanced tool usage patterns are not yet supported in the Vercel AI SDK; use the xAI SDK or OpenAI SDK.
- Source: https://docs.grok.com/developers/tools/advanced-usage (retrieved 2026-12-07)

## Related

- [Function calling](./function-calling.md)
- [Tool usage details](https://docs.grok.com/developers/tools/tool-usage-details)
- [Multi-turn agentic state](./multi-turn-agentic-state.md)
