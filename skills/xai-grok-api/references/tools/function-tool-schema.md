---
source: https://docs.grok.com/developers/tools/function-calling
---

# Function Tool Schema, Tool Choice and Parallel Calls

Tool schema fields, `tool_choice` values, parallel function calling and the parameters-root constraint.

## Signature / Usage

```json
{
  "type": "object",
  "properties": {
    "location": {
      "type": "string",
      "description": "City name"
    },
    "unit": {
      "type": "string",
      "enum": ["celsius", "fahrenheit"],
      "default": "celsius"
    }
  },
  "required": ["location"]
}
```

A root `oneOf` of objects is also accepted:

```json
{
  "oneOf": [
    {
      "type": "object",
      "properties": {
        "kind": { "const": "email" },
        "address": { "type": "string" }
      },
      "required": ["kind", "address"]
    },
    {
      "type": "object",
      "properties": {
        "kind": { "const": "sms" },
        "phone": { "type": "string" }
      },
      "required": ["kind", "phone"]
    }
  ]
}
```

Processing parallel calls (Responses API):

```python
# response.output may contain multiple function_call items
outputs = []
for item in response.output:
    if item.type == "function_call":
        result = tools_map[item.name](**json.loads(item.arguments))
        outputs.append({"type": "function_call_output", "call_id": item.call_id, "output": json.dumps(result)})
response = client.responses.create(
    model="grok-4.7",
    input=outputs,
    tools=tools,
    previous_response_id=response.id,
)
```

## Options / Props

### Tool schema fields

| Field | Required | Description |
| --- | --- | --- |
| `name` | Yes | Unique identifier for the tool |
| `description` | No | What the tool does. Treated as empty if omitted; a clear description helps the model decide when to use it |
| `parameters` | Yes | JSON Schema defining function inputs |

### Tool choice

| Value | Behavior |
| --- | --- |
| `"auto"` | Model decides whether to call a tool (default) |
| `"required"` | Model must call at least one tool |
| `"none"` | Disable tool calling |
| `{"type": "function", "name": "..."}` | Force a specific tool |

## Notes

- On the legacy Chat Completions API, force a specific tool with `{"type": "function", "function": {"name": "..."}}` instead. Each endpoint rejects the other's shape.
- By default, parallel function calling is enabled; the model can request multiple tool calls in a single response. Process all of them before continuing. Disable with `parallel_tool_calls: false` in your request.
- A request can include up to a maximum of 1,000 tools. Requests over the limit are rejected with a `400` error.
- The root of a `parameters` schema must be an object (`"type": "object"`); nest any other types inside `properties`. A root `anyOf` or `oneOf` also works when every branch is itself an object.
- A tool whose `parameters` root is neither an object nor a union of objects (for example, a scalar, an array, or an `anyOf`/`oneOf` with a non-object branch) cannot be compiled into a tool-call grammar and is rejected with a `400` error that names the tool.
- If the model repeats calls or mixes up results across turns, the official docs point to `/developers/advanced-api-usage/troubleshooting-tool-call-ids`.
- Source: https://docs.grok.com/developers/tools/function-calling (retrieved 2026-12-07)

## Related

- [Function calling](./function-calling.md)
- [Tool usage details](https://docs.grok.com/developers/tools/tool-usage-details)
