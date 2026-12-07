---
source: https://geminicli.com/docs/cli/telemetry#metrics
---

# Telemetry metrics and traces

Custom metrics, GenAI semantic-convention metrics, and trace span attributes exported by Gemini CLI.

## Signature / Usage

Detailed trace attributes (full prompts and tool outputs) are disabled by default. Enable them by setting `telemetry.traces` to `true` (or `GEMINI_TELEMETRY_TRACES_ENABLED=true`).

Snippet taken from https://geminicli.com/docs/cli/telemetry (Local telemetry section):

```json
{
  "telemetry": {
    "enabled": true,
    "target": "local",
    "outfile": ".gemini/telemetry.log"
  }
}
```

## Options / Props

### Custom metrics

| Metric | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.session.count` | Incremented once per CLI startup. | - |
| `gemini_cli.onboarding.start` (Counter, Int) | Incremented when the authentication flow begins. | - |
| `gemini_cli.onboarding.success` (Counter, Int) | Incremented when the user onboarding flow completes successfully. | `user_tier` (string) |
| `gemini_cli.tool.call.count` | Counts tool calls. | `function_name` (string), `success` (boolean), `decision` (string: "accept", "reject", "modify", or "auto_accept"), `tool_type` (string: "mcp" or "native") |
| `gemini_cli.tool.call.latency` | Measures tool call latency (in ms). | `function_name` (string) |
| `gemini_cli.api.request.count` | Counts all API requests. | `model` (string), `status_code` (int or string), `error_type` (string, optional) |
| `gemini_cli.api.request.latency` | Measures API request latency (in ms). | `model` (string) |
| `gemini_cli.token.usage` | Counts input, output, thought, cache, and tool tokens. | `model` (string), `type` (string: "input", "output", "thought", "cache", or "tool") |
| `gemini_cli.file.operation.count` | Counts file operations. | `operation` (string: "create", "read", or "update"), `lines` (int, optional), `mimetype` (string, optional), `extension` (string, optional), `programming_language` (string, optional) |
| `gemini_cli.lines.changed` | Counts added or removed lines. | `function_name` (string, optional), `type` (string: "added" or "removed") |
| `gemini_cli.chat_compression` | Counts compression operations. | `tokens_before` (int), `tokens_after` (int) |
| `gemini_cli.chat.invalid_chunk.count` | Counts invalid stream chunks. | - |
| `gemini_cli.chat.content_retry.count` | Counts content error retries. | - |
| `gemini_cli.chat.content_retry_failure.count` | Counts requests where all retries failed. | - |
| `gemini_cli.slash_command.model.call_count` | Counts model selections. | `slash_command.model.model_name` (string) |
| `gemini_cli.model_routing.latency` | Measures routing decision latency. | `routing.decision_model` (string), `routing.decision_source` (string), `routing.approval_mode` (string) |
| `gemini_cli.model_routing.failure.count` | Counts routing failures. | `routing.decision_source` (string), `routing.error_message` (string), `routing.approval_mode` (string) |
| `gemini_cli.agent.run.count` | Counts agent runs. | `agent_name` (string), `terminate_reason` (string) |
| `gemini_cli.agent.duration` | Measures agent run duration. | `agent_name` (string) |
| `gemini_cli.agent.turns` | Counts turns per agent run. | `agent_name` (string) |
| `gemini_cli.plan.execution.count` | Counts plan executions. | `approval_mode` (string) |
| `gemini_cli.ui.flicker.count` | Counts terminal flicker events. | - |

### Performance metrics

| Metric | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.startup.duration` | Measures startup time by phase. | `phase` (string), `details` (map, optional) |
| `gemini_cli.memory.usage` | Measures heap and RSS memory. | `memory_type` (string: "heap_used", "heap_total", "external", "rss"), `component` (string, optional) |
| `gemini_cli.cpu.usage` | Measures CPU usage percentage. | `component` (string, optional) |
| `gemini_cli.tool.queue.depth` | Measures tool execution queue depth. | - |
| `gemini_cli.tool.execution.breakdown` | Breaks down tool time by phase. | `function_name` (string), `phase` (string: "validation", "preparation", "execution", "result_processing") |

### GenAI semantic convention metrics

These follow standard OpenTelemetry GenAI semantic conventions (https://github.com/open-telemetry/semantic-conventions/blob/main/docs/gen-ai/gen-ai-metrics.md).

| Metric | Description |
| --- | --- |
| `gen_ai.client.token.usage` | Counts tokens used per operation. |
| `gen_ai.client.operation.duration` | Measures operation duration in seconds. |

### Standard span attributes (traces)

| Attribute | Description |
| --- | --- |
| `gen_ai.operation.name` | High-level operation (for example, `tool_call`, `llm_call`, `user_prompt`, `system_prompt`, `agent_call`, or `schedule_tool_calls`). |
| `gen_ai.agent.name` | Set to `gemini-cli`. |
| `gen_ai.agent.description` | The service agent description. |
| `gen_ai.input.messages` | Input data or metadata. |
| `gen_ai.output.messages` | Output data or results. |
| `gen_ai.request.model` | Request model name. |
| `gen_ai.response.model` | Response model name. |
| `gen_ai.prompt.name` | The prompt name. |
| `gen_ai.tool.name` | Executed tool name. |
| `gen_ai.tool.call_id` | Unique ID for the tool call. |
| `gen_ai.tool.description` | Tool description. |
| `gen_ai.tool.definitions` | Tool definitions in JSON format. |
| `gen_ai.usage.input_tokens` | Number of input tokens. |
| `gen_ai.usage.output_tokens` | Number of output tokens. |
| `gen_ai.system_instructions` | System instructions in JSON format. |
| `gen_ai.conversation.id` | The CLI session ID. |

## Notes

- Traces provide an under-the-hood view of agent and backend operations, useful for debugging tool interactions and optimizing performance.
- The source has no fenced code in its Metrics and Traces sections; the fenced example is borrowed from the same page.
- Source: https://geminicli.com/docs/cli/telemetry (v0.72.1, retrieved 2026-12-07)

## Related

- [Telemetry](./telemetry.md)
- [Telemetry logs](./telemetry-logs.md)
