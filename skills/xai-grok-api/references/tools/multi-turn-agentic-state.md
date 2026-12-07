---
source: https://docs.grok.com/developers/tools/advanced-usage
---

# Multi-turn Conversations with Agentic State

Keep reasoning, tool calls and tool responses across turns, either stored remotely on SpaceXSI servers or returned as encrypted content.

## Signature / Usage

Store the conversation history remotely:

```python
import os

from xai_sdk import Client
from xai_sdk.chat import user
from xai_sdk.tools import web_search, x_search
client = Client(api_key=os.getenv("XAI_API_KEY"))
# First turn.
chat = client.chat.create(
    model="grok-4.7",  # reasoning model
    tools=[web_search(), x_search()],
    store_messages=True,
)
chat.append(user("What is SpaceXSI?"))
print("\n\n##### First turn #####\n")
for response, chunk in chat.stream():
    print(chunk.content, end="", flush=True)
print("\n\nUsage for first turn:", response.server_side_tool_usage)

# Second turn.
chat = client.chat.create(
    model="grok-4.7",  # reasoning model
    tools=[web_search(), x_search()],
    # pass the response id of the first turn to continue the conversation
    previous_response_id=response.id,
)

chat.append(user("What is its latest mission?"))
print("\n\n##### Second turn #####\n")
for response, chunk in chat.stream():
    print(chunk.content, end="", flush=True)
print("\n\nUsage for second turn:", response.server_side_tool_usage)
```

Encrypted content (ZDR):

```python
chat = client.chat.create(
    model="grok-4.7",  # reasoning model
    tools=[web_search(), x_search()],
    use_encrypted_content=True,
)
chat.append(user("What is SpaceXSI?"))
```

## Options / Props

| Option | Where | Description |
| --- | --- | --- |
| `store_messages=True` | first request | Stores the entire conversation history on SpaceXSI servers, including reasoning, server-side tool calls and responses |
| `previous_response_id=response.id` | follow-up request | Resumes from the stored response |
| `use_encrypted_content=True` | first request | Returns encrypted reasoning and tool output to the client so it can be included in the next turn's context |

## Notes

- The follow-up conversation does not need to use the same tools, model parameters or other configuration; it is hydrated with the full agentic state from the previous interaction.
- Encrypted content is for ZDR (Zero Data Retention) users or anyone who does not want remote storage: append the response (`chat.append(response)`) to the conversation before calling `chat.sample()` or `chat.stream()` again.
- OpenAI SDK equivalent: `include=["reasoning.encrypted_content"]` and passing `response.output` items back in `input`.
- For stateful responses in general, the official page points to `/developers/model-capabilities/text/generate-text`.
- Not yet supported in the Vercel AI SDK.
- Source: https://docs.grok.com/developers/tools/advanced-usage (retrieved 2026-12-07)

## Related

- [Mixing client-side and server-side tools](./mixing-client-and-server-tools.md)
- [Tool combinations](./tool-combinations.md)
