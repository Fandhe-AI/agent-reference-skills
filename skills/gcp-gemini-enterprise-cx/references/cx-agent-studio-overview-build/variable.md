---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/variable
---

# Variables

Variables store and retrieve data across conversational turns so agents keep context. All variables are defined the same way in the agent builder and referenced in instructions either as static variables (`{{variable_name}}`) or dynamic variables (`{variable_name}`).

## Signature / Usage

### Static variable reference

```text
You are a helpful shopping assistant.
Please follow these business rules: {{business_rules}}.
```

### Update a variable from Python tool code

The official page says "A global variable called `context` is available to use in your Python tool code"; `value` stands for the new value you assign (the official example does not define it).

```python
context.state["variable_name"] = value
```

## Notes

- Variable data: **Name** (snake case); **Type** (**Text**: string values; **Number**: numeric values; **True/False**: boolean values; **Custom schema (advanced)**: JSON object or complex list schema, shown as **Custom schema** in the variables table); **Make this a list** (Text and Number only; shown as **List**, default values entered as a comma-separated list); **Set a default value at the start of the conversation** (optional; enter a **Default value**, or a sample JSON object in **Schema (JSON)** for custom schema variables; when cleared, the variable starts as `null`); **Notes (optional)** (for your team, mapped to the `description` field in the API; the agent doesn't use it).
- Built-in session context variables: `$context.project_id`, `$context.project_number`, `$context.location`, `$context.app_id`, `$context.session_id`, `$context.turn_index` (app-level and session-level resource IDs); `$context.variables.variable_name` (a specific agent variable value); `$context.variables` (all agent variable values as an object).
- Static variables are compiled into the agent prompt before the model call as a direct 1:1 text substitution; best for infrequently updated values (configuration data, rigid business rules, large contextual payloads). They maximize instruction following quality. To include or exclude instructions conditionally use modular components (`{% if %}` blocks) instead of storing instruction text in a variable.
- Not in the official docs: a static variable is substituted straight into the instruction text, so take a static variable, including a large contextual payload, only from configuration that administrators control; never fill it from conversation input or externally fetched data, and handle those separately from instructions, for example as tool results.
- Warning from the source: changing rendered instruction text during a conversation (updating a `{{variable_name}}` value or switching `{% if %}` branches) invalidates prompt caching, which can lead to higher model call latency.
- Dynamic variables can be updated by tools, callbacks or API requests at any point; their new values are appended to the conversation history as `state update` events, for example `<state_update>var_name: value</state_update>`. Disadvantages: if a long session exceeds the context window limit the agent may forget values lost when trimming history; instruction adherence can be slightly lower and latency higher because the value sits further from the instruction.
- The agent itself cannot update a variable; tools and callbacks can. Variables use ADK context state, and a global `context` variable is available in Python tool code.
- Warning from the source: instruction templates are rendered after the `before_agent` callback and before the `before_model` callback. Updates in `before_agent` take effect on the current turn; updates in `before_model` are not reflected in the rendered instructions until subsequent turns. Use `before_agent_callback` to update variables that control the current turn's instructions.
- Saving end-user input: agents can't update variables from instructions, so define a Python tool with a typed parameter and write it to `context.variables` or call `set_variable()`. A value captured this way is unverified user input: don't treat it as proof of identity (not in the official docs).
- Passing variables to tools: prefer deterministic injection for session state and sensitive data (`context.variables.get()` or `get_variable` in Python tools, `x-ces-session-context` in OpenAPI tools, custom headers in MCP tools, `before_tool_callback`). Use instruction references (`{variable_name}` or `{{variable_name}}` with `{@TOOL: tool_name}`) only when the model must choose between a stored variable and the user's latest message.
- The built-in `$context.*` variables are available to OpenAPI and MCP tools in HTTP headers or request parameters; they cannot be referenced in instructions and cannot be manually overwritten.
- The source's instruction example for dynamic variables was left out: it has the agent call a balance lookup tool that updates a `current_account_balance` variable, and then tells the agent to always disclose that variable's value to the user, a value kept across turns. Because variables "store and retrieve data across conversational turns", `{current_account_balance}` keeps an earlier value when a later `LookupBalance` call fails or does not run, so that instruction could disclose stale or unverified account data. Reference a dynamic variable as `{variable_name}` in instructions, and disclose account data only after the lookup tool has verified the caller and succeeded in the current turn, clearing the variable when the lookup fails.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/variable (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [instruction.md](./instruction.md)
- [modular-components.md](./modular-components.md)
- [callback.md](./callback.md)
