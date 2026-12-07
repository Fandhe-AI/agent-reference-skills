---
source: https://docs.grok.com/developers/tools/overview
---

# Tools Overview

The Grok API supports tool calling: built-in server-side tools (web search, X search, code execution, image generation, collections search, remote MCP) and custom function calling.

## Signature / Usage

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import web_search, x_search, code_execution

client = Client(api_key=os.getenv("XAI_API_KEY"))
chat = client.chat.create(
    model="grok-4.7",
    tools=[
        web_search(),
        x_search(),
        code_execution(),
    ],
)

chat.append(user("What are the latest updates from SpaceXSI?"))

for response, chunk in chat.stream():
    if chunk.content:
        print(chunk.content, end="", flush=True)

print("\nCitations:", response.citations)
```

## Options / Props

| Type | Description | Examples |
| --- | --- | --- |
| Built-in Tools | Server-side tools managed by SpaceXSI that execute automatically | Web Search, X Search, Code Interpreter, Image Generation, Collections Search |
| Function Calling | Custom functions you define that the model can invoke | Database queries, API calls, custom business logic |

## Notes

- Built-in tools run on SpaceXSI's servers: you provide the tool configuration, and the API handles execution and returns results. Function calling lets you define your own tools that the model requests and you execute.
- Tool requests are priced on two components: token usage and tool invocations. See the official pricing page (`/developers/pricing#tools-pricing`).
- How it works: (1) analyzes the query, (2) decides to call a tool or answer, (3) executes the tool (built-in) or returns a tool call request (function calling), (4) processes results and continues until sufficient information is gathered, (5) returns the final response with citations where applicable.
- Source spelling of the company name ("SpaceXSI" in these pages, "xAI" elsewhere) is kept as in the official docs.
- This is the xAI Grok API (`https://api.x.ai/v1`, `xai-sdk`, Responses API compatible with the OpenAI SDK); it is distinct from the inference provider Groq.
- Source: https://docs.grok.com/developers/tools/overview (retrieved 2026-12-07)

## Related

- [Function calling](./function-calling.md)
- [Web search](https://docs.grok.com/developers/tools/web-search)
- [X search](https://docs.grok.com/developers/tools/x-search)
- [Code execution](./code-execution.md)
- [Image generation](./image-generation.md)
- [Collections search](./collections-search.md)
- [Citations](./citations.md)
