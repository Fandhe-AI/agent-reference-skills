---
source: https://docs.grok.com/developers/tools/advanced-usage
---

# Tool Combinations and Images in Context

Send several server-side tools in one request and include images in the conversation context.

## Signature / Usage

```python
from xai_sdk.tools import web_search, x_search, code_execution

# Example tool combinations for different scenarios
research_setup = [web_search(), code_execution()]
news_setup = [web_search(), x_search()]
comprehensive_setup = [web_search(), x_search(), code_execution()]
```

```python
research_setup = {
  "tools": [
    {"type": "web_search"},
    {"type": "code_interpreter"}
  ]
}

news_setup = {
  "tools": [
    {"type": "web_search"},
    {"type": "x_search"}
  ]
}
```

Image in context (xAI SDK):

```python
import os

from xai_sdk import Client
from xai_sdk.chat import image, user
from xai_sdk.tools import web_search, x_search

# Create the client and define the server-side tools to use
client = Client(api_key=os.getenv("XAI_API_KEY"))
chat = client.chat.create(
    model="grok-4.7",  # reasoning model
    tools=[web_search(), x_search()],
    include=["verbose_streaming"],
)

# Add an image to the conversation
chat.append(
    user(
        "Search the internet and tell me what kind of dog is in the image below.",
        "And what is the typical lifespan of this dog breed?",
        image(
            "https://pbs.twimg.com/media/G3B7SweXsAAgv5N?format=jpg&name=900x900"
        ),
    )
)
```

## Options / Props

| If you're trying to... | Consider activating... | Because... |
| --- | --- | --- |
| **Research & analyze data** | Web Search + Code Execution | Web search gathers information, code execution analyzes and visualizes it |
| **Aggregate news & social media** | Web Search + X Search | Get comprehensive coverage from both traditional web and social platforms |
| **Extract insights from multiple sources** | Web Search + X Search + Code Execution | Collect data from various sources then compute correlations and trends |
| **Monitor real-time discussions** | X Search + Web Search | Track social sentiment alongside authoritative information |

## Notes

- Include the tools to activate in the `tools` array; the model orchestrates between them based on the task.
- Use `include=["verbose_streaming"]` to watch tool calls, reasoning token counts, and read `response.citations`, `response.usage`, `response.server_side_tool_usage` and `response.tool_calls` after streaming.
- Images can be passed in the initial conversation context before an agentic request.
- Not yet supported in the Vercel AI SDK; use the xAI SDK or OpenAI SDK.
- Source: https://docs.grok.com/developers/tools/advanced-usage (retrieved 2026-12-07)

## Related

- [Web search](https://docs.grok.com/developers/tools/web-search)
- [X search](https://docs.grok.com/developers/tools/x-search)
- [Code execution](./code-execution.md)
