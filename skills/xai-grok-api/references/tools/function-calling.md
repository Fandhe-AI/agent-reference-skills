---
source: https://docs.grok.com/developers/tools/function-calling
---

# Function Calling

Define custom tools that the model can invoke; the model requests the call, you execute it locally, and return the result.

## Signature / Usage

```python
import os
import json
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
)

tools = [
    {
        "type": "function",
        "name": "get_temperature",
        "description": "Get current temperature for a location",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "City name"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"], "default": "fahrenheit"}
            },
            "required": ["location"]
        },
    },
]

response = client.responses.create(
    model="grok-4.7",
    input=[{"role": "user", "content": "What is the temperature in San Francisco?"}],
    tools=tools,
)

# Handle function calls, then send all results in one request
outputs = []
for item in response.output:
    if item.type == "function_call":
        args = json.loads(item.arguments)
        result = {"location": args["location"], "temperature": 59, "unit": args.get("unit", "fahrenheit")}
        outputs.append({"type": "function_call_output", "call_id": item.call_id, "output": json.dumps(result)})

if outputs:
    response = client.responses.create(
        model="grok-4.7",
        input=outputs,
        tools=tools,
        previous_response_id=response.id,
    )

for item in response.output:
    if item.type == "message":
        print(item.content[0].text)
```

### xAI SDK

```python
import os
import json

from xai_sdk import Client
from xai_sdk.chat import user, tool, tool_result

client = Client(api_key=os.getenv("XAI_API_KEY"))

# Define tools
tools = [
    tool(
        name="get_temperature",
        description="Get current temperature for a location",
        parameters={
            "type": "object",
            "properties": {
                "location": {"type": "string", "description": "City name"},
                "unit": {"type": "string", "enum": ["celsius", "fahrenheit"], "default": "fahrenheit"}
            },
            "required": ["location"]
        },
    ),
]

chat = client.chat.create(
    model="grok-4.7",
    tools=tools,
)
chat.append(user("What is the temperature in San Francisco?"))
response = chat.sample()

# Handle tool calls
if response.tool_calls:
    chat.append(response)
    for tc in response.tool_calls:
        args = json.loads(tc.function.arguments)
        # Execute your function
        result = {"location": args["location"], "temperature": 59, "unit": args.get("unit", "fahrenheit")}
        chat.append(tool_result(json.dumps(result), tool_call_id=tc.id))

    response = chat.sample()

print(response.content)
```

### Defining tools with Pydantic

```python
from typing import Literal
from pydantic import BaseModel, Field
from xai_sdk.chat import tool

class TemperatureRequest(BaseModel):
    location: str = Field(description="City and state, e.g. San Francisco, CA")
    unit: Literal["celsius", "fahrenheit"] = Field("fahrenheit", description="Temperature unit")

class CeilingRequest(BaseModel):
    location: str = Field(description="City and state, e.g. San Francisco, CA")

# Generate JSON schema from Pydantic models
tools = [
    tool(
        name="get_temperature",
        description="Get current temperature for a location",
        parameters=TemperatureRequest.model_json_schema(),
    ),
    tool(
        name="get_ceiling",
        description="Get current cloud ceiling for a location",
        parameters=CeilingRequest.model_json_schema(),
    ),
]
```

### Combining with built-in tools

```python
from xai_sdk.chat import tool
from xai_sdk.tools import web_search, x_search

tools = [
    web_search(),                    # Built-in: runs on SpaceXSI servers
    x_search(),                      # Built-in: runs on SpaceXSI servers
    tool(                            # Custom: runs on your side
        name="save_to_database",
        description="Save research results to the database",
        parameters={
            "type": "object",
            "properties": {
                "data": {"type": "string", "description": "Data to save"}
            },
            "required": ["data"]
        },
    ),
]

chat = client.chat.create(
    model="grok-4.7",
    tools=tools,
)
```

## Notes

- With streaming, the function call is returned in whole in a single chunk, not streamed across chunks.
- Flow: define tools with a name, description and JSON schema for parameters; include them in the request; the model returns a `tool_call` when it needs external data; execute locally and return the result; the model continues with your result.
- When mixing tools, built-in tools execute automatically on SpaceXSI servers; custom tools pause execution and return to you for handling.
- With the xAI SDK, `response.tool_calls` also lists the built-in calls the server already ran. Execute only the client-side ones: check `get_tool_call_type(tool_call) == "client_side_tool"` (from `xai_sdk.tools`) before looking a call up in your own functions.
- The official page also shows the Vercel AI SDK (`@ai-sdk/xai`, `tool()` with `zod` `inputSchema`, `stopWhen: stepCountIs(5)`), a `curl` request to `/v1/responses`, and a `tools_map` dispatch pattern; see the Source page.
- Function calling here is the xAI Grok API Responses-style `tools` array; it is not Claude Code or OpenAI Codex tooling.
- Source: https://docs.grok.com/developers/tools/function-calling (retrieved 2026-12-07)

## Related

- [Function tool schema, tool choice, parallel calls](./function-tool-schema.md)
- [Mixing client-side and server-side tools](./mixing-client-and-server-tools.md)
- [Tool usage details](https://docs.grok.com/developers/tools/tool-usage-details)
