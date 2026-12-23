# Configuring Agents

An agent configuration defines how the agent behaves. Supply it when creating a session or save it for reuse. The session holds the conversation and work; the saved agent holds reusable settings.

## Signature / Usage

```python
from openai import OpenAI

client = OpenAI()
agent = client.beta.agents.create(
    model="gpt-6-astra",
    instructions="Answer technical questions accurately.",
    reasoning={"summary": "auto"},
    timeout=360,
)
session = client.beta.agents.sessions.create(
    agent_id=agent.id,
    environment={"type": "none"},
    input="Explain how an agent connects to an MCP server.",
)
print(session.to_json())
```

Inline per-session configuration passes `agent={"model": ..., "instructions": ...}` instead of `agent_id`. Override a saved agent for one session by passing both `agent_id` and `agent`.

Update settings on an existing session (`POST /v1/agents/sessions/{session_id}`):

```json
{
  "agent": {
    "reasoning": { "effort": "low" },
    "service_tier": null
  }
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `agent.model` | string | Which model does the work |
| `agent.instructions` | string | What the agent should do and how it should behave |
| `agent.tools` | array | Actions the agent can take (web search, your functions, MCP, ...) |
| `agent.reasoning` | object | Reasoning settings (`effort`, `summary`) |
| `agent.text` | object | Output format (`text.format.schema`) |
| `agent.service_tier` | string \| null | Service tier; `null` restores automatic selection |
| `agent.multi_agent` | object | Subagent delegation settings |
| `agent_id` | string | ID of a saved agent whose configuration the session copies |
| `review` | `none` \| `auto_review` | Session-level (outside `agent`); `auto_review` automatically reviews supported approval requests; default `none` |
| `environment.type` | `none` \| `openai_hosted` \| `self_hosted` | Where the agent runs commands and works with files |

## Notes

- The Agents API supports these GPT-6 models among others: `gpt-6.3-astra`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-astra`, `gpt-6-sol`, `gpt-6-luna`.
- GPT-6.3 Astra does not support Ultrafast mode. When moving a saved agent or session that uses `"ultrafast"` to it, change `service_tier` in the same request, otherwise the update fails (saved agent: `"fast"` or `"auto"`; existing session: `"fast"` or `null`).
- Cross-session context: attach [memory and history stores](./memory-and-history.md). Ready-made configurations: [Prebuilt Agents](./prebuilt-agents.md).
- Size limit: keep combined instructions and tool configuration below 4 MiB (4,194,304 bytes). Files uploaded to the environment follow separate file limits.
- Saved-agent updates apply only to new sessions; each session copies the saved configuration at creation and keeps it.
- Saved-agent update semantics: omitted fields keep saved values; supplied objects replace the whole field (supplying `reasoning` with only `effort` clears the saved `summary`); `null` resets fields that accept it. Change or reset settings the new model does not support in the same request.
- Per-session overrides: supplied objects and arrays replace the entire field (supplying `tools` replaces the saved tool list); other settings are copied from the saved agent at creation. They do not change the saved agent or other sessions.
- Existing-session update: only `tools`, `model`, `reasoning.effort`, `service_tier` (plus `metadata`) can change; these are available in the beta and GA API contracts. Model, effort, and tier changes apply to new turns started by messages sent after the update completes; messages already in flight can use the previous settings, and an active turn keeps its settings, including when steered. The selected model must support the resulting settings or the update fails. The `agent` and `reasoning` objects merge supplied fields (omitted fields, including reasoning summary, stay unchanged) and reject `null`; `reasoning.effort: null` resets to the model default; `model` cannot be `null`; `metadata` replaces the full map (omit to preserve, `null` or `{}` to clear).
- Existing-session `tools` replaces the full tool list. Functions and MCP servers change on the next model call; built-in tools change by the next turn. Omit `tools` to preserve, or pass `null` or `[]` to clear.
- Cannot update `reasoning.summary`, `text`, `instructions`, or `multi_agent`; create a new session for those.
- Automatic action review: set the session-level `review` field to `"auto_review"` (alongside `agent` or `agent_id`, not inside the agent configuration) to automatically review supported approval requests; defaults to `"none"`. It also changes execution permissions, so check the environment prerequisites on the approvals page first. `review` can be updated only when the main task is idle and input submission has settled; otherwise the request returns `409 Conflict` and applies no changes. Requires a project with automatic review enabled and a session that supports it.
- Credentials stay in vaults, separate from the saved configuration.
- Environment: choose `none`, `openai_hosted`, or `self_hosted`. For OpenAI-hosted, choose a container size and configure packages, initial files, network access; environment templates can be reused across sessions.
- Source: https://developers.openai.com/api/docs/guides/agents-api/configuration (fetched 2026-11-14; model list, Ultrafast note, and links added 2026-12-23 from this page and https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra ).

## Related

- [Architecture](./architecture.md)
- [Functions](./functions.md)
- [MCP Connections](./mcp-connections.md)
- [Vaults](./vaults.md)
- [Plugins](./plugins.md)
- [Multi-agent (Agents API)](./multi-agent.md)
