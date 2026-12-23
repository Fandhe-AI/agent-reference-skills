---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/03_tool_calling.ipynb
---

# Tool calling

Describe functions as tools; run the calls the model returns and send the results back.

## Signature / Usage

```python
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current temperature for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name, such as Paris.",
                    }
                },
                "required": ["city"],
            },
        },
    }
]

messages = [{"role": "user", "content": "What's the temperature in Paris right now?"}]
response = client.chat.completions.create(
    model="muse-spark-1.3", messages=messages, tools=tools
)
choice = response.choices[0]
print("finish_reason:", choice.finish_reason)
for tc in choice.message.tool_calls or []:
    print(f"  wants: {tc.function.name}({tc.function.arguments})")
```

Send the assistant message that holds `tool_calls`, then one `tool` message per call:

```python
messages.append(choice.message)  # the assistant message that holds tool_calls
messages.append({"role": "tool", "tool_call_id": tool_call.id, "content": result})

final = client.chat.completions.create(
    model="muse-spark-1.3", messages=messages, tools=tools
)
print(final.choices[0].message.content)
```

Loop with a turn cap for several calls:

```python
for _ in range(5):
    response = client.chat.completions.create(
        model="muse-spark-1.3", messages=messages, tools=tools
    )
    message = response.choices[0].message
    if not message.tool_calls:
        print("Answer:", message.content)
        break
    cities = [json.loads(tc.function.arguments)["city"] for tc in message.tool_calls]
    print("Tool calls this turn:", cities)
    messages.append(message)
    for tc in message.tool_calls:
        city = json.loads(tc.function.arguments)["city"]
        messages.append(
            {"role": "tool", "tool_call_id": tc.id, "content": get_weather(city)}
        )
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `tools[].type` | `"function"`; Chat Completions accepts only function tools |
| `tools[].function` | `name`, `description`, `parameters` (JSON schema) |
| `tool_calls[].function.arguments` | JSON string |
| `tool_call_id` | Must match the call being answered |
| `tool_choice` | Only `"auto"` |

## Notes

- Sending a `tool` result without the preceding assistant message returns `HTTP 400`.
- Arguments come from the model. Parse and validate them before executing, and return an error string the model can recover from. The loop above trusts the `city` key for brevity.
- `get_weather` returns canned values in the notebook.
- In the second example the notebook sets `tool_call = choice.message.tool_calls[0]` and `result = get_weather(json.loads(tool_call.function.arguments)["city"])`. `client` and the `json` import are also outside the excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/03_tool_calling.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Function tools on Responses](../responses/function-tools.md)
- [Structured output](./structured-output.md)
