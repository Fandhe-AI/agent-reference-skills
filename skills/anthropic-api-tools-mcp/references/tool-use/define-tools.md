<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools / last verified: 2026-11-14 -->

# Define tools

Specify tool schemas, write effective descriptions, and control when Claude calls your tools via `tool_choice`.

## Signature / Usage

```json
{
  "name": "get_weather",
  "description": "Get the current weather in a given location",
  "input_schema": {
    "type": "object",
    "properties": {
      "location": {"type": "string", "description": "The city and state, e.g. San Francisco, CA"},
      "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
    },
    "required": ["location"]
  },
  "input_examples": [
    {"location": "San Francisco, CA", "unit": "fahrenheit"}
  ]
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| name | string | Tool name; must match `^[a-zA-Z0-9_-]{1,128}$` |
| description | string | Detailed plaintext description of what the tool does, when to use it, and how it behaves |
| input_schema | object | JSON Schema defining expected parameters |
| input_examples | array (optional) | Example input objects, schema-validated (invalid examples return 400); not supported for server tools or the computer / browser toolsets; adds ~20-50 tokens (simple) to ~100-200 tokens (nested) each |
| tool_choice.type: auto | — | Default when `tools` provided; Claude decides whether to call a tool |
| tool_choice.type: any | — | Claude must use one of the provided tools, no particular one forced |
| tool_choice.type: tool | — | Forces a specific named tool |
| tool_choice.type: none | — | Prevents any tool use; default when no `tools` provided |

## Notes

- Best practices: write extremely detailed descriptions (3-4+ sentences), consolidate related operations into fewer tools with an `action` parameter instead of many narrow tools, use service-prefixed names (`github_list_prs`) for namespacing, and return only high-signal, stable identifiers in tool responses.
- With `tool_choice: any` or `tool`, the API prefills the assistant turn, so Claude emits no natural-language text before the `tool_use` block, even if asked to explain.
- Changing `tool_choice` invalidates cached message blocks (prompt caching); tool definitions and system prompt remain cached.
- Forced tool use is not supported everywhere; where it is not, `any` and `tool` fail while `auto` and `none` still work. Manual extended thinking (`thinking: {type: "enabled"}`) is incompatible with `any` / `tool` (use `auto` or `none`). Adaptive thinking itself does not block forced tool use (models with thinking on by default, such as Claude Opus 5 and Claude Haiku 5.5, accept it).
- Claude Fable 5.2 and 5.1, Claude Mythos 5.2 and 5.1, Claude Opus 5.6 and 5.5, and Claude Sonnet 5.6 and 5.5 reject `tool_choice` `any` and `tool` with a 400 error regardless of thinking settings. Use `auto` with strict tool use to guarantee schema-valid tool inputs, or structured outputs when you need a response in a fixed JSON shape; prompting still influences which tool `auto` picks. `none` is also supported.
- A forced call skips thinking on every model that accepts forced tool use: the response starts with the `tool_use` block and has no `thinking` block. To let the model think first, use `auto` with a prompt instruction.
- On models that support forced tool use, combine `tool_choice: any` with `strict: true` (Strict tool use) to guarantee both a tool call and schema-conforming input.
- Parameters that ask Claude for its reasoning or step-by-step thinking can trigger a `reasoning_extraction` refusal; ask for a short explanation or supporting evidence instead.
- Custom tools are available on every model and platform. In Claude Managed Agents, declare them on the agent with `type` `"custom"`; calls arrive as `agent.custom_tool_use` events and you reply with `user.custom_tool_result` events.
- For the full set of optional tool-definition properties (`cache_control`, `strict`, `defer_loading`, `allowed_callers`), see Tool reference.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools (fetched 2026-11-14; forced tool use model list checked 2026-12-23)

## Related

- [handle-tool-calls](./handle-tool-calls.md)
- [tool-runner](./tool-runner.md)
- [tool-reference](./tool-reference.md)
- [strict-tool-use](./strict-tool-use.md)
