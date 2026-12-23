<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use / last verified: 2026-11-14 -->

# Strict tool use

Set `strict: true` on a tool definition to make Claude's tool inputs follow your JSON Schema.

## Signature / Usage

```json
{
  "name": "get_weather",
  "description": "Get the current weather in a given location",
  "strict": true,
  "input_schema": {
    "type": "object",
    "properties": {
      "location": {"type": "string", "description": "The city and state, e.g. San Francisco, CA"},
      "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
    },
    "required": ["location"],
    "additionalProperties": false
  }
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| strict | boolean | Top-level property alongside `name`/`description`/`input_schema`; makes tool names and inputs follow your tool definitions |

## Notes

- Guarantees when the stop reason is `tool_use`: `input` strictly follows `input_schema`, and `name` is always valid (from provided tools or server tools). With any other stop reason there is no such guarantee (see "When a call does not match" below).
- Without strict mode, Claude might return incompatible types (`"2"` instead of `2`) or omit required fields; `strict: true` addresses this; still check the stop reason before you run a call (see below).
- On models that support forced tool use, combine with `tool_choice: {"type": "any"}` to get both a tool call and inputs that match your schema (check the stop reason as above). Claude Fable 5.2 and 5.1, Mythos 5.2 and 5.1, Opus 5.6 and 5.5, and Sonnet 5.6 and 5.5 reject `tool_choice` `any` / `tool` (400); use `auto` with strict tool use there (see define-tools.md).
- The `computer_toolset_20260801` and `browser_toolset_20260801` entries do not accept `strict: true`; a request that sets it on either entry is rejected.
- Uses the same grammar compilation pipeline as structured outputs; supports the same JSON Schema subset (see Structured Outputs docs for limitations).
- Tool schemas compiled for strict mode are cached up to 24 hours since last use; prompts/responses are not retained beyond the API response. Strict tool use is HIPAA eligible, but PHI must not be included in `input_schema` property names, `enum`/`const` values, or `pattern` regexes — only in message content.
- Not supported together with programmatic tool calling (see programmatic-tool-calling.md).
- Availability: every model; stable on Claude API, Amazon Bedrock (incl. bedrock-runtime), Claude Platform on AWS, Claude Models on Google Cloud (Anthropic managed and Google managed), and Microsoft Foundry. Zero data retention: qualified (excludes Covered Models); only the JSON schema is cached, up to 24 hours since last use.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use and https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools (fetched 2026-12-23; changed points updated, rest of page last verified 2026-11-14)

### When a call does not match

- A strict tool call might not match its schema, or might name a client tool that is not in the request. On models later than Claude 5.5, the response can then hold fewer tool calls than you expect, with no error. In rare cases it stops with `stop_reason: "schema_enforcement_failed"`. Discard such a response and do not run its calls (see Troubleshooting structured outputs in the official docs).
- Thinking that the response does not return can count toward the output token limit, and the response might include no more thinking blocks. Compaction at a token threshold and tool result clearing might not run again until the next request. In requests governed by Inference hooks, the response can stop with `schema_enforcement_failed` instead of running server tools or MCP tools.
- A strict server tool runs only on a call that matches. Code execution is the exception.

### Streaming strict tool calls

- A strict tool's input can arrive all at once when the call ends, or one parameter at a time; plan for both. The `tool_use` block starts when its first input is ready.
- A call can end unfinished after you have received part of it. The block then stays open: no `content_block_stop` event, input cut short, and no block follows. The stream ends with `stop_reason: "schema_enforcement_failed"`, an early stop such as `max_tokens`, or an `error` event. Do not send the open block back in your next request.
- **Warning (official):** run the tool calls in a response only if the stream ends with `message_stop` and the stop reason is `tool_use`. After any other stop or an `error` event, the last call might be incomplete, and even a closed block is not safe to run.

## Related

- [define-tools](./define-tools.md)
- [tool-reference](./tool-reference.md)
- [programmatic-tool-calling](./programmatic-tool-calling.md)
