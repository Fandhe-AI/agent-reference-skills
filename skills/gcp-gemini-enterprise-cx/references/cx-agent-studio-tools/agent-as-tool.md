---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/agent-as-tool
---

# Agent as a tool

An existing agent can be used as a tool, so an active agent reuses the capabilities of another agent without handing off the conversation. The agent-as-a-tool can be called synchronously or asynchronously.

## Signature / Usage

### Sample instructions for asynchronous tool calls

```text
* You MUST acknowledge the user's request with a short, conversational
  word or phrase (e.g., 'Okay', 'Got it', 'One second') prior to
  calling asynchronous tools.
* For tools that execute asynchronously, ignore 'pending' results
  and continue conversing with the user while waiting for the complete result.
* NEVER notify the user that a function result is 'pending'.
* Do NOT call the same tool again while waiting for a complete result
  from a previous call of that same tool.
* If {@TOOL: your_agent_tool} has follow up questions for the user,
  be sure to relay the answers back to the tool.
```

### Configuration

Create an agent-as-a-tool with the normal tool creation button on the right side of the agent builder, or with the **Create agent as a tool** context menu in an agent's title bar. Configuration items:

- **Agent**: The target agent for this tool.
- **Name**: The tool name.
- **Description**: Optional tool description.
- **Advanced > Asynchronous**: When enabled (the default), the active agent continues the session while the tool runs in the background.

## Notes

- Use asynchronous behavior when the agent-as-a-tool involves notable latency due to multiple LLM and tool calls: the active agent can continue the conversation while the work is done in the background and summarize the findings when it completes. Use synchronous behavior to reuse existing agent behavior without handing off.
- When your agent application uses an audio model, specify a text model for the agent being used as a tool. This allows larger, slower models for the tool while the active agent uses a smaller, faster model; audio agent applications don't allow overriding the agent's model except when the agent is used as a tool.
- Instructions for asynchronous calls: handle the immediate "pending" response in instructions, tell the agent to let the user know it is working on a response, instruct it to avoid calling the same tool while waiting, and note that the agent-as-a-tool may request additional information from the user.
- Limitations: an agent can call multiple agent-as-a-tools in parallel but not the same tool in parallel. It is not possible to assign the tool to the tool's root agent.
- Distance line: this is Google's CX Agent Studio feature; it is unrelated to Claude Code subagents, the Claude Agent SDK, or the OpenAI Agents SDK.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/agent-as-tool (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [tool.md](./tool.md)
- [a2a-protocol.md](./a2a-protocol.md)
