---
source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs#structured-outputs-with-tools
---

# Structured outputs with tools

Combine structured outputs with server-side agentic tools or client-side function calling to get type-safe responses from tool-augmented queries.

## Signature / Usage

Agentic tool (web search) with a Pydantic schema:

```python
from pydantic import BaseModel, Field

class ProofInfo(BaseModel):
    name: str = Field(description="Name of the proof or paper")
    authors: str = Field(description="Authors of the proof")
    year: str = Field(description="Year published")
    summary: str = Field(description="Brief summary of the approach")
```

OpenAI SDK:

```python
response = client.responses.parse(
    model="grok-4.7",
    input="Find the latest machine-checked proof of the four color theorem.",
    tools=[
        {"type": "web_search"}
    ],
    text_format=ProofInfo,
)

proof = response.output_parsed
```

xAI SDK (`web_search` from `xai_sdk.tools`, `user` from `xai_sdk.chat`):

```python
chat = client.chat.create(
    model="grok-4.7",
    tools=[web_search()],
)

chat.append(user("Find the latest machine-checked proof of the four color theorem."))

response, proof = chat.parse(ProofInfo)
```

Client-side function tool loop (xAI SDK), then parse:

```python
from pydantic import BaseModel, Field

class CollatzResult(BaseModel):
    starting_number: int = Field(description="The input number")
    steps: int = Field(description="Number of steps to reach 1")
```

```python
import os
import json
from pydantic import BaseModel, Field

from xai_sdk import Client
from xai_sdk.chat import tool, tool_result, user

# CollatzResult schema defined above

def collatz_steps(n: int) -> int:
    """Returns the number of steps for n to reach 1 in the Collatz sequence."""
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps

collatz_tool = tool(
    name="collatz_steps",
    description="Compute the number of steps for a number to reach 1 in the Collatz sequence",
    parameters={
        "type": "object",
        "properties": {
            "n": {"type": "integer", "description": "The starting number"},
        },
        "required": ["n"],
    },
)

client = Client(api_key=os.getenv("XAI_API_KEY"))
chat = client.chat.create(
    model="grok-4.7",
    tools=[collatz_tool],
)

chat.append(user("Use the collatz_steps tool to find how many steps it takes for 20250709 to reach 1."))

# Handle tool calls until we get a final response
while True:
    response = chat.sample()
    
    if not response.tool_calls:
        break
    
    chat.append(response)
    for tc in response.tool_calls:
        args = json.loads(tc.function.arguments)
        result = collatz_steps(args["n"])
        chat.append(tool_result(str(result), tool_call_id=tc.id))

# Parse the final response into structured output
response, result = chat.parse(CollatzResult)

print(f"Starting number: {result.starting_number}")
print(f"Steps to reach 1: {result.steps}")
```

## Notes

- Works with agentic tool calling (server-side tools such as web search, X search, and code execution) and with function calling (user-supplied tools you execute yourself).
- In the OpenAI SDK JavaScript example the schema is passed as `text: { format: { type: "json_schema", name: ..., schema: ..., strict: true } }` and the result read from the `output_text` content of the `message` item.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs (retrieved 2026-12-07)

## Related

- [Structured outputs](./structured-outputs.md)
- [JSON schema support](./json-schema-support.md)
