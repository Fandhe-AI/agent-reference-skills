---
source: https://docs.grok.com/developers/model-capabilities/text/multi-agent
---

# Multi agent

Realtime Multi-agent Research (beta) lets Grok orchestrate multiple agents that collaborate on deep, multi-step research. Use model `grok-4.20-multi-agent`.

## Signature / Usage

```python
response = client.responses.create(
    model="grok-4.20-multi-agent",
    input=[
        {
            "role": "user",
            "content": "Research the latest breakthroughs in quantum computing and summarize the key findings.",
        },
    ],
    tools=[
        {"type": "web_search"},
        {"type": "x_search"},
    ],
)
```

Agent count (4 agents) with the OpenAI SDK and the xAI SDK:

```python
    reasoning={"effort": "low"},
```

```python
chat = client.chat.create(
    model="grok-4.20-multi-agent",
    agent_count=16,
)
```

## Options / Props

| SDK / API | Parameter | 4 Agents | 16 Agents |
|---|---|---|---|
| xAI SDK | `agent_count` | `4` | `16` |
| OpenAI SDK | `reasoning.effort` | `"low"` or `"medium"` | `"high"` or `"xhigh"` |
| Vercel AI SDK | `reasoningEffort` | `"low"` or `"medium"` | `"high"` or `"xhigh"` |
| REST API | `reasoning.effort` | `"low"` or `"medium"` | `"high"` or `"xhigh"` |

## Notes

- Beta: the API interface and behavior may change and may include breaking changes.
- Multiple agents discuss and collaborate; a designated leader agent synthesizes the discussion and returns the final answer. Supported model: `grok-4.20-multi-agent`.
- Built-in tools (`web_search`, `x_search`, `code_execution`, `collections_search`) run in a server-side agent loop and incur additional cost; remote MCP tools are also supported. It also works without any tools.
- Output behavior: only the leader's tool calls and final response are returned. Sub-agent state is encrypted and included only when `use_encrypted_content` is `True` in the xAI SDK.
- 4 agents suit quick, focused queries; 16 agents suit deep research and use significantly more tokens and latency.
- Multi-turn works with `previous_response_id`.
- Billing: all tokens (input, output, reasoning) from the leader and sub-agents and all server-side tool calls by any agent are billed; monitor `usage` and `server_side_tool_usage`.
- Prompting guide: set scope and depth explicitly, ask for structured output, specify sources or perspectives, break complex research into a conversation, and provide context.
- Limitations: only leader output is exposed; no client-side (function calling) or custom tools; Chat Completions API is not supported (use the xAI SDK or the Responses API); cap output with `max_output_tokens` (`max_tokens` is rejected with `400` on `/v1/responses`).
- "Agent" here means Grok API multi-agent research, not Claude Code subagents or OpenAI Codex subagents (see anthropic-claude-code-extend, openai-codex) nor the Grok Build agents (xai-grok-build skill).
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/text/multi-agent (retrieved 2026-12-07)

## Related

- [Reasoning](./reasoning.md)
- [Conversation state](./conversation-state.md)
