<!-- source: https://platform.claude.com/docs/en/managed-agents/permission-policies / last verified: 2026-12-10 (model IDs updated 2026-12-23) -->

# Permission policies

Control whether tool calls run automatically or wait for approval: the built-in agent toolset, MCP toolsets, and custom tools. Your application runs custom tools itself, so it must check each call's outcome before running it.

## Signature / Usage

```json
{
  "type": "agent_toolset_20260401",
  "default_config": { "permission_policy": { "type": "always_ask" } },
  "configs": [
    { "name": "bash", "permission_policy": { "type": "always_ask" } }
  ]
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `always_allow` | policy | Executes automatically with no confirmation; default for the agent toolset and for custom tools |
| `always_ask` | policy | Session pauses and waits for approval; default for MCP toolsets |
| `auto` | policy | The server evaluates each call and runs it, denies it, or pauses for your approval; no toolset uses it by default |
| `default_config.permission_policy` | object | Applies to every tool in a toolset |
| `configs[].permission_policy` | object | Overrides the default for an individual tool (agent toolset) or MCP tool (by MCP tool name) |

## Let the server evaluate each call with `auto`

Set `permission_policy` to `{"type": "auto"}` in a toolset's `default_config` or a `configs` entry; the agent toolset and MCP toolsets both accept it. The server evaluates each call from the tool, the call's input, and the session's content so far, so two calls to the same tool can be treated differently. Outcomes:

- **Runs:** the server determines the call is safe; it runs as under `always_allow`.
- **Denied:** the server evaluates the call as high-risk; the tool does not run. The agent receives an error tool result `Permission to use {tool_name} has been denied.` with `is_error: true`. The session keeps running, and your client cannot override the denial.
- **Pauses for approval:** the server reaches no determination; the session pauses as under `always_ask`.

```json
{
  "type": "agent_toolset_20260401",
  "default_config": { "permission_policy": { "type": "auto" } },
  "configs": [{ "name": "bash", "permission_policy": { "type": "always_ask" } }]
}
```

What you post in `user.message` events counts as your intent and can lead the server to allow a call it would otherwise deny; it does not read intent from a tool result, a fetched webpage, an MCP server's response, or a message between session threads. If you relay untrusted end-user input in `user.message` events, the server reads it as your intent too. `auto` is not a human checkpoint: a call judged safe runs before anyone sees it, and its effects might not be reversible. Use `always_ask` on tools whose calls a person must review.

## See how each call was evaluated

Under any policy, each `agent.tool_use` and `agent.mcp_tool_use` event carries `evaluated_permission` (`"allow"`, `"ask"`, or `"deny"`). Most events also carry an `evaluation` object whose `type` names the policy that produced the outcome; under `auto` it also records the server's determination, plus a `reason_code` when the outcome is `ask` or `deny`.

| `evaluation` | Top-level `evaluated_permission` | Meaning |
|--------------|----------------------------------|---------|
| `{"type": "always_allow"}` | `"allow"` | Resolved policy is `always_allow`; the call ran. |
| `{"type": "always_ask"}` | `"ask"` | Resolved policy is `always_ask`; the call paused for approval. |
| `{"type": "auto", "evaluated_permission": {"type": "allow"}}` | `"allow"` | Under `auto`, judged safe; ran. |
| `{"type": "auto", "evaluated_permission": {"type": "ask", "reason_code": "indeterminate"}}` | `"ask"` | Under `auto`, no determination; paused for approval. |
| `{"type": "auto", "evaluated_permission": {"type": "deny", "reason_code": "high_risk"}}` | `"deny"` | Under `auto`, evaluated as high-risk; denied. |
| `{"type": "auto", "evaluated_permission": {"type": "deny", "reason_code": "indeterminate"}}` | `"deny"` | Under `auto`, denied without a determination, such as when the organization is out of credits or at a spend limit. |

`evaluation` is absent when the agent names a tool that is not enabled in the session (the server denies without evaluating a policy: `evaluated_permission: "deny"` and no `evaluation`), and on events recorded before `evaluation` was introduced (read `"allow"` as `always_allow` and `"ask"` as `always_ask`). A `reason_code` is for your client to branch on and audit, not text to show end users. Tolerate an `evaluation.type` or `reason_code` you don't recognize. Under any policy, `agent.custom_tool_use` events also carry `evaluated_permission` (and `evaluation`) when the tool sets a `permission_policy`; see "Custom tools" below.

## Custom tools

Before you set a policy on a custom tool, make sure your application acts on each call's outcome. Otherwise, it can run denied calls or calls that are waiting for approval. Older tool runners and environment workers can run denied calls too, so update to the latest SDK version first.

Add `permission_policy` to the custom tool definition. With `auto`, the server relies on the tool's name and description, so describe what the tool changes. A custom tool with no policy defaults to `always_allow` (API responses now show `always_allow` on such tools; update `ant` before your next `ant apply`).

```bash
curl -fsSL https://api.anthropic.com/v1/agents \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{
    "name": "Support Agent",
    "model": "claude-opus-5-6",
    "tools": [
      {
        "type": "custom",
        "name": "add_ticket_note",
        "description": "Add an internal note to one support ticket and return the note ID.",
        "input_schema": {
          "type": "object",
          "properties": {
            "ticket_id": {"type": "string", "description": "The ticket ID"},
            "note": {"type": "string", "description": "The text of the note"}
          },
          "required": ["ticket_id", "note"]
        },
        "permission_policy": {"type": "auto"}
      }
    ]
  }'
```

In your application, check `evaluated_permission` on each `agent.custom_tool_use` event before you run the tool:

- `allow`: run the tool and send the `user.custom_tool_result`.
- `ask`: send `user.tool_confirmation` first (`tool_use_id`, `result`), and run the tool only if you allowed it.
- `deny`: skip the call. The server closes the call with an error result itself; a result you send for that id has no effect and the agent continues.

Skip any call that closed before you ran it, such as after an interrupt. The tool runners in Python SDK 2.16.0, TypeScript SDK 1.16.0, Go SDK 2.17.0, and later, and the environment workers in those versions, handle this logic; your application still sends the confirmation for an `ask` call.

## Notes

- On an `always_ask` tool call: an `agent.tool_use`/`agent.mcp_tool_use` event fires, then `session.status_idle` with `stop_reason.type: "requires_action"` and blocking event IDs in `stop_reason.event_ids`. Respond with `user.tool_confirmation` events (`tool_use_id`, `result: "allow"|"deny"`, optional `deny_message`) — several can be sent in one request.
- Policies are set on the agent's `tools` config at creation or update; running sessions keep the config they were created with, updates apply to sessions created afterward.

- Under `auto`, the checks are not billed on Anthropic-hosted Claude Managed Agents. On Amazon Bedrock, an agent toolset or MCP toolset sent with no permission policy gets `auto` (or `always_ask` where `auto` is unavailable); there and on self-hosted Claude Managed Agents, an `agent.custom_tool_use` event has `evaluated_permission` only if one of the agent's custom tools sets a `permission_policy`.
- Source: https://platform.claude.com/docs/en/managed-agents/permission-policies.md (fetched 2026-12-10); API reference https://platform.claude.com/docs/en/api/beta/agents/create.md (custom tool `permission_policy`, default `always_allow`). The page's curl examples now send `anthropic-version: 2026-10-21`.
- Custom tool permission policies were announced in the 2026-12-09 release notes.

## Related

- [Tools](./tools.md)
- [MCP connector](./mcp-connector.md)
