---
source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs#structured-outputs-with-tools
---

# Structured outputs with tools

Combine structured outputs with server-side agentic tools or client-side function calling to get type-safe responses from tool-augmented queries.

## Signature / Usage

Agentic tool (web search) with a Pydantic schema, OpenAI SDK:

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

xAI SDK:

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
```

## Notes

- Works with agentic tool calling (server-side tools such as web search, X search, and code execution) and with function calling (user-supplied tools you execute yourself).
- In the OpenAI SDK JavaScript example the schema is passed as `text: { format: { type: "json_schema", name: ..., schema: ..., strict: true } }` and the result read from the `output_text` content of the `message` item.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/structured-outputs (retrieved 2026-12-07)

## Related

- [Structured outputs](./structured-outputs.md)
- [JSON schema support](./json-schema-support.md)
