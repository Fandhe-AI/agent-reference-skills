---
source: https://geminicli.com/docs/cli/telemetry#logs
---

# Telemetry logs

Timestamped log events emitted by Gemini CLI, grouped by category, with their attributes.

## Signature / Usage

Write telemetry (including these log events) to a local file:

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

### Sessions

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.config` | Emitted at startup with the CLI configuration. | `model` (string), `embedding_model` (string), `sandbox_enabled` (boolean), `core_tools_enabled` (string), `approval_mode` (string), `api_key_enabled` (boolean), `vertex_ai_enabled` (boolean), `log_user_prompts_enabled` (boolean), `file_filtering_respect_git_ignore` (boolean), `debug_mode` (boolean), `mcp_servers` (string), `mcp_servers_count` (int), `mcp_tools` (string), `mcp_tools_count` (int), `output_format` (string), `extensions` (string), `extension_ids` (string), `extensions_count` (int), `auth_type` (string), `worktree_active` (boolean), `github_workflow_name` (string, optional), `github_repository_hash` (string, optional), `github_event_name` (string, optional), `github_pr_number` (string, optional), `github_issue_number` (string, optional), `github_custom_tracking_id` (string, optional) |
| `gemini_cli.user_prompt` | Emitted when you submit a prompt. | `prompt_length` (int), `prompt_id` (string), `prompt` (string; excluded if `telemetry.logPrompts` is `false`), `auth_type` (string) |

### Approval mode

| Event | Description | Attributes |
| --- | --- | --- |
| `approval_mode_switch` | Logs when you change the approval mode. | `from_mode` (string), `to_mode` (string) |
| `approval_mode_duration` | Records time spent in an approval mode. | `mode` (string), `duration_ms` (int) |
| `plan_execution` | Logs when you execute a plan and switch from plan mode to active execution. | `approval_mode` (string) |

### Tools

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.tool_call` | Emitted for each tool (function) call. | `function_name` (string), `function_args` (string), `duration_ms` (int), `success` (boolean), `decision` (string: "accept", "reject", "auto_accept", or "modify"), `error` (string, optional), `error_type` (string, optional), `prompt_id` (string), `tool_type` (string: "native" or "mcp"), `mcp_server_name` (string, optional), `extension_name` (string, optional), `extension_id` (string, optional), `content_length` (int, optional), `start_time` (number, optional), `end_time` (number, optional), `metadata` (object, optional; may include `model_added_lines`, `model_removed_lines`, `user_added_lines`, `user_removed_lines` (number), `ask_user` (object)) |
| `gemini_cli.tool_output_truncated` | Logs when tool output is truncated. | `tool_name` (string), `original_content_length` (int), `truncated_content_length` (int), `threshold` (int), `lines` (int), `prompt_id` (string) |
| `gemini_cli.edit_strategy` | Records the chosen edit strategy. | `strategy` (string) |
| `gemini_cli.edit_correction` | Records the result of an edit correction. | `correction` (string: "success" or "failure") |
| `gen_ai.client.inference.operation.details` | Detailed GenAI operation data aligned with OpenTelemetry conventions. | `gen_ai.request.model` (string), `gen_ai.provider.name` (string), `gen_ai.operation.name` (string), `gen_ai.input.messages` (json string), `gen_ai.output.messages` (json string), `gen_ai.response.finish_reasons` (array of strings), `gen_ai.usage.input_tokens` (int), `gen_ai.usage.output_tokens` (int), `gen_ai.request.temperature` (float), `gen_ai.request.top_p` (float), `gen_ai.request.top_k` (int), `gen_ai.request.max_tokens` (int), `gen_ai.system_instructions` (json string), `server.address` (string), `server.port` (int) |

### Files

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.file_operation` | Emitted for each file creation, read, or update. | `tool_name` (string), `operation` (string: "create", "read", or "update"), `lines` (int, optional), `mimetype` (string, optional), `extension` (string, optional), `programming_language` (string, optional) |

### API

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.api_request` | Request sent to Gemini API. | `model` (string), `prompt_id` (string), `role` (string: "user", "model", or "system"), `request_text` (string, optional) |
| `gemini_cli.api_response` | Response received from Gemini API. | `model` (string), `status_code` (int or string), `duration_ms` (int), `input_token_count` (int), `output_token_count` (int), `cached_content_token_count` (int), `thoughts_token_count` (int), `tool_token_count` (int), `total_token_count` (int), `prompt_id` (string), `auth_type` (string), `finish_reasons` (array of strings), `response_text` (string, optional) |
| `gemini_cli.api_error` | Logs when an API request fails. | `error.message` (string), `model_name` (string), `duration` (int), `prompt_id` (string), `auth_type` (string), `error_type` (string, optional), `status_code` (int or string, optional), `role` (string, optional) |
| `gemini_cli.malformed_json_response` | Logs when a JSON response cannot be parsed. | `model` (string) |

### Model routing

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.slash_command` | Logs slash command execution. | `command` (string), `subcommand` (string, optional), `status` (string: "success" or "error") |
| `gemini_cli.slash_command.model` | Logs model selection via slash command. | `model_name` (string) |
| `gemini_cli.model_routing` | Records model router decisions and reasoning. | `decision_model` (string), `decision_source` (string), `routing_latency_ms` (int), `reasoning` (string, optional), `failed` (boolean), `error_message` (string, optional), `approval_mode` (string) |

### Chat and streaming

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.chat_compression` | Logs chat context compression events. | `tokens_before` (int), `tokens_after` (int) |
| `gemini_cli.chat.invalid_chunk` | Logs invalid chunks received in a stream. | `error_message` (string, optional) |
| `gemini_cli.chat.content_retry` | Logs retries due to content errors. | `attempt_number` (int), `error_type` (string), `retry_delay_ms` (int), `model` (string) |
| `gemini_cli.chat.content_retry_failure` | Logs when all content retries fail. | `total_attempts` (int), `final_error_type` (string), `total_duration_ms` (int, optional), `model` (string) |
| `gemini_cli.conversation_finished` | Logs when a conversation session ends. | `approvalMode` (string), `turnCount` (int) |

### Resilience

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.flash_fallback` | Logs switch to a flash model fallback. | `auth_type` (string) |
| `gemini_cli.ripgrep_fallback` | Logs fallback to standard grep. | `error` (string, optional) |
| `gemini_cli.web_fetch_fallback_attempt` | Logs web-fetch fallback attempts. | `reason` (string: "private_ip" or "primary_failed") |
| `gemini_cli.agent.recovery_attempt` | Logs attempts to recover from agent errors. | `agent_name` (string), `attempt_number` (int), `success` (boolean), `error_type` (string, optional) |

### Extensions

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.extension_install` | Logs when you install an extension. | `extension_name` (string), `extension_version` (string), `extension_source` (string), `status` (string) |
| `gemini_cli.extension_uninstall` | Logs when you uninstall an extension. | `extension_name` (string), `status` (string) |
| `gemini_cli.extension_enable` | Logs when you enable an extension. | `extension_name` (string), `setting_scope` (string) |
| `gemini_cli.extension_disable` | Logs when you disable an extension. | `extension_name` (string), `setting_scope` (string) |

### Agent runs

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.agent.start` | Logs when an agent run begins. | `agent_id` (string), `agent_name` (string) |
| `gemini_cli.agent.finish` | Logs when an agent run completes. | `agent_id` (string), `agent_name` (string), `duration_ms` (int), `turn_count` (int), `terminate_reason` (string) |

### IDE and UI

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.ide_connection` | Logs IDE companion connections. | `connection_type` (string) |
| `kitty_sequence_overflow` | Logs terminal control sequence overflows. | `sequence_length` (int), `truncated_sequence` (string) |

### Miscellaneous

| Event | Description | Attributes |
| --- | --- | --- |
| `gemini_cli.rewind` | Logs when the conversation state is rewound. | `outcome` (string) |
| `gemini_cli.conseca.verdict` | Logs security verdicts from ConSeca. | `verdict` (string), `decision` (string: "accept", "reject", or "modify"), `reason` (string, optional), `tool_name` (string, optional) |
| `gemini_cli.hook_call` | Logs execution of lifecycle hooks. | `hook_name` (string), `hook_type` (string), `duration_ms` (int), `success` (boolean) |
| `gemini_cli.tool_output_masking` | Logs when tool output is masked for privacy. | `tokens_before` (int), `tokens_after` (int), `masked_count` (int), `total_prunable_tokens` (int) |
| `gemini_cli.keychain.availability` | Logs keychain availability checks. | `available` (boolean) |
| `gemini_cli.startup_stats` | Logs detailed startup performance statistics. | `phases` (json array of startup phases), `os_platform` (string), `os_release` (string), `is_docker` (boolean) |

## Notes

- In the source, `gemini_cli.startup_stats` is nested after `gemini_cli.keychain.availability` inside the same collapsible block; it is listed here as a separate event.
- Common attributes on all data: `session.id`, `installation.id`, `active_approval_mode`, and `user.email` (when authenticated).
- `prompt` is excluded when `telemetry.logPrompts` is `false`.
- Source: https://geminicli.com/docs/cli/telemetry (v0.72.1, retrieved 2026-12-07)

## Related

- [Telemetry](./telemetry.md)
- [Telemetry metrics and traces](./telemetry-metrics-traces.md)
