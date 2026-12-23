<!-- source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting / last verified: 2026-12-23 -->

# Structured outputs on later models

Behavior on models later than Claude 5.5 (version number above 5.5). A response that doesn't match your schema stops with `schema_enforcement_failed`.

## Signature / Usage

Check the stop reason before you parse:

```python
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Extract the name: John Smith wants a demo.",
        }
    ],
    output_config={
        "format": {
            "type": "json_schema",
            "schema": {
                "type": "object",
                "properties": {"name": {"type": "string"}},
                "required": ["name"],
                "additionalProperties": False,
            },
        }
    },
)

if response.stop_reason == "end_turn":
    texts = [block.text for block in response.content if block.type == "text"]
    print(json.loads(texts[-1])["name"])
else:
    print(f"No usable output: {response.stop_reason}")
```

## Options / Props

| Difference | Behavior on later models |
|---|---|
| `schema_enforcement_failed` | 200 response, `stop_details` is `null`; `content` can be empty or the JSON cut short; a non-matching strict tool call and the calls after it are left out. Billed, with `usage` |
| Early stops | Leave room for about twice the expected output (unreturned output can count toward `max_tokens`); run tools only when the stop reason is `tool_use` |
| Schema keywords | Most non-JSON-Schema keywords (e.g. `nullable`, `x-order`) return 400. `example`, `ge`/`gt`/`le`/`lt`, `multiple_of`, `max_digits`, `decimal_places` return 400 only on an object or next to `anyOf` / `$ref`; elsewhere accepted but not enforced |
| Complexity limits | 256 strict tools per request plus internal limits (Claude 5.5 and earlier: 20 strict tools, 24 optional parameters, 16 union-typed parameters) |
| Compilation errors | All models: 429 `schema_compilation_rate_limit_exceeded` (529 on Google Cloud Google managed and Amazon Bedrock). Later models: 529 `overloaded_error` while the API is busy compiling; schemas compile again after any change, including a `description` |
| Property order | Read values by key; only required properties in JSON outputs keep schema order |
| `enum` / `const` | Values match the schema exactly |

## Notes

- To recover: discard the response, don't run its tool calls, leave it out of history, and send the request again (server tools can run again; on a message thread use a new create request). If it keeps failing, check that prompt and schema ask for the same keys and values.
- A schema request runs on a later model only if you name that model in `model` or a `fallbacks` entry (an alias or `fallbacks: "default"` doesn't move it there).
- Use `type: ["string", "null"]` (or `anyOf` with `{"type": "null"}`) instead of `nullable`.
- Missing values can be made up; keep properties required and allow `null`. Optional properties might be skipped, and arrays in JSON outputs might stop after the first item.
- With server tools, read JSON from the last `text` block (the Python / TypeScript parse helpers read the first one). Web search citations are not carried into the JSON.
- Elsewhere: Amazon Bedrock returns a 400 error or ends the stream with an error instead; Message Batches report `succeeded`; OpenAI SDK compatibility reports `finish_reason: length`. SDKs don't retry this stop reason.
- Source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs/schema-rules (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs/earlier-models (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/structured-outputs (retrieved 2026-12-23)

## Related

- [Structured outputs](./structured-outputs.md)
- [Handling stop reasons](./handling-stop-reasons.md)
