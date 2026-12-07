---
source: https://antigravity.google/docs/hooks
---

# Hook matchers and supported tools

Regular-expression matchers for `PreToolUse` / `PostToolUse` hooks and the tool names and arguments they can match.

## Signature / Usage

```text
"run_command"
"run_command|read_file"
"call_mcp_tool|mcp_.*"
"browser_.*"
```

## Options / Props

Matcher forms:

| Matcher | Matches |
| --- | --- |
| `""` or `"*"` | All tools. |
| `"run_command"` | Exactly `run_command`. |
| `"run_command\|read_file"` | Either tool. |
| `"call_mcp_tool\|mcp_.*"` | Both default lazy-loaded MCP tool calls (`call_mcp_tool`) and eager MCP tools (`mcp_<server>_<tool>`). |
| `"browser_.*"` | Any tool starting with `browser_`. |

Supported tools and arguments:

| Category | Tool | Arguments |
| --- | --- | --- |
| File and directory | `read_file` | `Path`, `StartLine` (optional), `EndLine` (optional), `ByteOffset` (optional) |
| File and directory | `write_file` | `Path`, `Content`, `Overwrite` (optional), `Append` (optional), `ArtifactMetadata` (optional) |
| File and directory | `edit_file` | `Path`, `Target`, `Replacement`, `ArtifactMetadata` (optional) |
| Search and research | `search_web` | `query`, `domain` (optional) |
| System and execution | `run_command` | `CommandLine`, `WaitMsBeforeAsync`, `IsDaemon` (optional), `BypassSandbox` (optional), `NotificationTimeoutSeconds` (optional), `toolSummary` |
| System and execution | `manage_task` | `Action` (`'list'`, `'kill'`, `'status'`, `'send_input'`), `TaskId` (optional), `Input` (optional) |
| System and execution | `schedule` | `DurationSeconds` (optional), `CronExpression` (optional), `MaxIterations` (optional), `TimerCondition` (optional), `Prompt`, `IsDaemon` (optional), `ExactTiming` (optional) |
| System and execution | `call_mcp_tool` | `ServerName`, `ToolName`, `Arguments` (default lazy-loaded MCP tool; MCP tools configured with `"eager": true` invoke `mcp_<server>_<tool>` directly instead) |
| System and execution | `list_resources` | `ServerName` |
| System and execution | `read_resource` | `ServerName`, `Uri` |
| Agent collaboration | `invoke_subagent` | `Subagents` (array of specs with `Prompt`, `Role`, `TypeName`, `Workspace` (optional)) |
| Agent collaboration | `define_subagent` | `name`, `description`, `system_prompt`, `enable_mcp_tools` (optional), `enable_write_tools` (optional), `enable_subagent_tools` (optional) |
| Agent collaboration | `send_message` | `Recipient`, `Message` |
| Agent collaboration | `manage_subagents` | `Action` (`'list'`, `'kill'`, `'kill_all'`), `ConversationIds` (optional) |
| Interaction and media | `ask_question` | `questions` (array of questions with `question`, `options`, `is_multi_select`) |
| Interaction and media | `generate_image` | `Prompt`, `ImageName`, `ImagePaths` (optional) |

## Notes

- Matchers apply to `PreToolUse` and `PostToolUse` only; they are regular expressions in the `matcher` field.
- Hook matchers compare against the active tool name verbatim (`read_file`, `write_file`, `edit_file`) and do not rewrite retired legacy names (`view_file`, `write_to_file`, `replace_file_content`).
- Distinct from Claude Code hook matchers (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and Gemini CLI (google-gemini-cli); tool names are Antigravity-specific.
- Source: https://antigravity.google/docs/hooks (retrieved 2026-12-07)

## Related

- [hooks.md](./hooks.md)
- [hook-input-output.md](./hook-input-output.md)
