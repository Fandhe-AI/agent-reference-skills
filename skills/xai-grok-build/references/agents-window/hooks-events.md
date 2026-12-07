---
source: https://docs.grok.com/build/agents-window/hooks
---

# Hook events reference

Input and output schemas for each Agents Window hook event. All hooks receive a common base set of fields in addition to their hook-specific fields.

## Signature / Usage

Common input (all hooks):

```json
{
  "conversation_id": "string",
  "generation_id": "string",
  "model": "string",
  "model_id": "string",
  "model_params": [{ "id": "string", "value": "string" }],
  "hook_event_name": "string",
  "cursor_version": "string",
  "workspace_roots": ["<path>"],
  "user_email": "string | null",
  "transcript_path": "string | null"
}
```

preToolUse:

```json
// Input
{
  "tool_name": "Shell",
  "tool_input": { "command": "npm install", "working_directory": "/project" },
  "tool_use_id": "abc123",
  "cwd": "/project",
  "model": "claude-opus-4-7-thinking-max",
  "model_id": "claude-opus-4-7",
  "model_params": [
    { "id": "thinking", "value": "true" },
    { "id": "context", "value": "1m" },
    { "id": "effort", "value": "max" }
  ],
  "agent_message": "Installing dependencies..."
}

// Output
{
  "permission": "allow" | "deny",
  "user_message": "<message shown in client when denied>",
  "agent_message": "<message sent to agent when denied>",
  "updated_input": { "command": "npm ci" }
}
```

postToolUse:

```json
// Input
{
  "tool_name": "Shell",
  "tool_input": { "command": "npm test" },
  "tool_output": "{\"exitCode\":0,\"stdout\":\"All tests passed\"}",
  "tool_use_id": "abc123",
  "cwd": "/project",
  "duration": 5432,
  "model": "claude-opus-4-7-thinking-max",
  "model_id": "claude-opus-4-7",
  "model_params": [
    { "id": "thinking", "value": "true" },
    { "id": "context", "value": "1m" },
    { "id": "effort", "value": "max" }
  ]
}

// Output
{
  "updated_mcp_tool_output": { "modified": "output" },
  "additional_context": "Test coverage report attached."
}
```

postToolUseFailure:

```json
// Input
{
  "tool_name": "Shell",
  "tool_input": { "command": "npm test" },
  "tool_use_id": "abc123",
  "cwd": "/project",
  "error_message": "Command timed out after 30s",
  "failure_type": "timeout" | "error" | "permission_denied",
  "duration": 5000,
  "is_interrupt": false
}

// Output
{
  "additional_context": "Tests time out on CI runners. Retry with --maxWorkers=2."
}
```

subagentStart:

```json
// Input
{
  "subagent_id": "abc-123",
  "subagent_type": "generalPurpose",
  "task": "Explore the authentication flow",
  "parent_conversation_id": "conv-456",
  "tool_call_id": "tc-789",
  "subagent_model": "claude-sonnet-4-20250514",
  "is_parallel_worker": false,
  "git_branch": "feature/auth"
}

// Output
{
  "permission": "allow" | "deny",
  "user_message": "<message shown when denied>"
}
```

subagentStop:

```json
// Input
{
  "subagent_type": "generalPurpose",
  "status": "completed" | "error" | "aborted",
  "task": "Explore the authentication flow",
  "description": "Exploring auth flow",
  "summary": "<subagent output summary>",
  "duration_ms": 45000,
  "message_count": 12,
  "tool_call_count": 8,
  "loop_count": 0,
  "modified_files": ["src/auth.ts"],
  "agent_transcript_path": "/path/to/subagent/transcript.txt"
}

// Output
{
  "followup_message": "<auto-continue with this message>"
}
```

beforeShellExecution / beforeMCPExecution:

```json
// beforeShellExecution input
{
  "command": "<full terminal command>",
  "cwd": "<current working directory>",
  "sandbox": false
}

// beforeMCPExecution input
{
  "tool_name": "<tool name>",
  "tool_input": "<json params>",
  "mcp_server_name": "<server name from mcp.json>"
}
// Plus either (HTTP/SSE servers):
{ "url": "<server url>", "mcp_server_url": "<server url>" }
// Or (stdio servers):
{ "command": "<launch command and args>" }

// Output
{
  "permission": "allow" | "deny" | "ask",
  "user_message": "<message shown in client>",
  "agent_message": "<message sent to agent>"
}
```

afterShellExecution:

```json
// Input
{
  "command": "<full terminal command>",
  "output": "<full terminal output>",
  "duration": 1234,
  "sandbox": false
}
```

afterMCPExecution:

```json
// Input
{
  "tool_name": "<tool name>",
  "tool_input": "<json params>",
  "mcp_server_name": "<server name from mcp.json>",
  "result_json": "<tool result json>",
  "duration": 1234
}
```

afterFileEdit:

```json
// Input
{
  "file_path": "<absolute path>",
  "edits": [{ "old_string": "<search>", "new_string": "<replace>" }]
}
```

beforeReadFile:

```json
// Input
{
  "file_path": "<absolute path>",
  "content": "<file contents>",
  "attachments": [
    {
      "type": "file" | "rule",
      "file_path": "<absolute path>"
    }
  ]
}

// Output
{
  "permission": "allow" | "deny",
  "user_message": "<message shown when denied>"
}
```

beforeTabFileRead:

```json
// Input
{
  "file_path": "<absolute path>",
  "content": "<file contents>"
}

// Output
{
  "permission": "allow" | "deny"
}
```

afterTabFileEdit:

```json
// Input
{
  "file_path": "<absolute path>",
  "edits": [
    {
      "old_string": "<search>",
      "new_string": "<replace>",
      "range": {
        "start_line_number": 10,
        "start_column": 5,
        "end_line_number": 10,
        "end_column": 20
      },
      "old_line": "<line before edit>",
      "new_line": "<line after edit>"
    }
  ]
}

// Output
{
  // No output fields currently supported
}
```

beforeSubmitPrompt:

```json
// Input
{
  "prompt": "<user prompt text>",
  "attachments": [
    {
      "type": "file" | "rule",
      "file_path": "<absolute path>"
    }
  ]
}

// Output
{
  "continue": true | false,
  "user_message": "<message shown to user when blocked>"
}
```

afterAgentResponse:

```json
// Input
{
  "text": "<assistant final text>"
}
```

afterAgentThought:

```json
// Input
{
  "text": "<fully aggregated thinking text>",
  "duration_ms": 5000
}

// Output
{
  // No output fields currently supported
}
```

stop:

```json
// Input
{
  "status": "completed" | "aborted" | "error",
  "loop_count": 0
}
```

```json
// Output
{
  "followup_message": "<message text>"
}
```

sessionStart:

```json
// Input
{
  "session_id": "<unique session identifier>",
  "is_background_agent": true | false,
  "composer_mode": "agent" | "ask" | "edit"
}
```

```json
// Output
{
  "env": { "<key>": "<value>" },
  "additional_context": "<context to add to conversation>"
}
```

sessionEnd:

```json
// Input
{
  "session_id": "<unique session identifier>",
  "reason": "completed" | "aborted" | "error" | "window_close" | "user_close",
  "duration_ms": 45000,
  "is_background_agent": true | false,
  "final_status": "<status string>",
  "error_message": "<error details if reason is 'error'>"
}
```

```json
// Output
{
  // No output fields - fire and forget
}
```

preCompact:

```json
// Input
{
  "trigger": "auto" | "manual",
  "context_usage_percent": 85,
  "context_tokens": 120000,
  "context_window_size": 128000,
  "message_count": 45,
  "messages_to_compact": 30,
  "is_first_compaction": true | false
}
```

```json
// Output
{
  "user_message": "<message to show when compaction occurs>"
}
```

workspaceOpen:

```json
// Input
{
  "hook_event_name": "workspaceOpen",
  "cursor_version": "string",
  "workspace_roots": ["<absolute path>"],
  "user_email": "string | null"
}

// Output
{
  "pluginPaths": ["<absolute path>", "..."]
}
```

## Options / Props

### Common input fields

| Field | Type | Description |
|-------|------|-------------|
| `conversation_id` | string | Stable ID of the conversation across many turns |
| `generation_id` | string | The current generation that changes with every user message |
| `model` | string | Legacy model slug configured for the composer that triggered the hook |
| `model_id` | string (optional) | Structured ID for the selected model, when available |
| `model_params` | array (optional) | Selected model parameters, such as thinking, context, or effort. Each item has an `id` and `value`. |
| `hook_event_name` | string | Which hook is being run |
| `cursor_version` | string | Grok Build application version (e.g. "1.7.2") |
| `workspace_roots` | string\[] | The list of root folders in the workspace (normally one, but multiroot workspaces can have multiple) |
| `user_email` | string \| null | Email address of the authenticated user, if available |
| `transcript_path` | string \| null | Path to the main conversation transcript file (null if transcripts disabled) |

### preToolUse output

| Output Field | Type | Description |
|--------------|------|-------------|
| `permission` | string | `"allow"` to proceed, `"deny"` to block. `"ask"` is accepted by the schema but not enforced for `preToolUse` today. |
| `user_message` | string (optional) | Message shown to the user when the action is denied |
| `agent_message` | string (optional) | Message fed back to the agent when the action is denied |
| `updated_input` | object (optional) | Modified tool input to use instead |

### postToolUse fields

| Field | Type | Description |
|-------|------|-------------|
| `duration` (input) | number | Execution time in milliseconds |
| `tool_output` (input) | string | JSON-stringified result payload from the tool (not raw terminal text) |
| `updated_mcp_tool_output` (output) | object (optional) | For MCP tools only: replaces the tool output seen by the model |
| `additional_context` (output) | string (optional) | Extra context injected into the conversation after the tool result |

### postToolUseFailure fields

| Field | Type | Description |
|-------|------|-------------|
| `error_message` (input) | string | Description of the failure |
| `failure_type` (input) | string | Type of failure: `"error"`, `"timeout"`, or `"permission_denied"` |
| `duration` (input) | number | Time in milliseconds until the failure occurred |
| `is_interrupt` (input) | boolean | Whether this failure was caused by a user interrupt/cancellation |
| `additional_context` (output) | string (optional) | Extra context injected into the conversation after the failed tool result |

### subagentStart fields

| Field | Type | Description |
|-------|------|-------------|
| `subagent_id` (input) | string | Unique identifier for this subagent instance |
| `subagent_type` (input) | string | Type of subagent: `generalPurpose`, `explore`, `shell`, etc. |
| `task` (input) | string | The task description given to the subagent |
| `parent_conversation_id` (input) | string | Conversation ID of the parent agent session |
| `tool_call_id` (input) | string | ID of the tool call that triggered the subagent |
| `subagent_model` (input) | string | Model the subagent will use |
| `is_parallel_worker` (input) | boolean | Whether this subagent is running as a parallel worker |
| `git_branch` (input) | string (optional) | Git branch the subagent will operate on, if applicable |
| `permission` (output) | string | `"allow"` to proceed, `"deny"` to block. `"ask"` is not supported for `subagentStart` and is treated as `"deny"`. |
| `user_message` (output) | string (optional) | Message shown to the user when the subagent is denied |

### subagentStop fields

| Field | Type | Description |
|-------|------|-------------|
| `subagent_type` (input) | string | Type of subagent: `generalPurpose`, `explore`, `shell`, etc. |
| `status` (input) | string | `"completed"`, `"error"`, or `"aborted"` |
| `task` (input) | string | The task description given to the subagent |
| `description` (input) | string | Short description of the subagent's purpose |
| `summary` (input) | string | Output summary from the subagent |
| `duration_ms` (input) | number | Execution time in milliseconds |
| `message_count` (input) | number | Number of messages exchanged during the subagent session |
| `tool_call_count` (input) | number | Number of tool calls the subagent made |
| `loop_count` (input) | number | Number of times a `subagentStop` follow-up has already triggered for this subagent (starts at 0) |
| `modified_files` (input) | string\[] | Files the subagent modified |
| `agent_transcript_path` (input) | string \| null | Path to the subagent's own transcript file (separate from the parent conversation) |
| `followup_message` (output) | string (optional) | Auto-continue with this message. Only consumed when `status` is `"completed"`. |

### beforeMCPExecution / afterMCPExecution fields

| Field | Type | Description |
|-------|------|-------------|
| `tool_name` | string | Name of the MCP tool about to run |
| `tool_input` | string | JSON params string that will be passed to the tool |
| `mcp_server_name` | string | The server's key in its `mcp.json` (for example, `linear`). Use this to recognize a specific server. |
| `mcp_server_url` | string | Server URL, present only for HTTP/SSE servers |
| `url` | string | Same as `mcp_server_url`; present only for HTTP/SSE servers |
| `command` | string | The stdio launch command and arguments joined with spaces; present only for stdio servers |
| `result_json` (after) | string | JSON string of the tool response |
| `duration` (after) | number | Duration in milliseconds spent executing the MCP tool (excludes approval wait time) |

### afterShellExecution fields

| Field | Type | Description |
|-------|------|-------------|
| `command` | string | The full terminal command that was executed |
| `output` | string | Full output captured from the terminal |
| `duration` | number | Duration in milliseconds spent executing the shell command (excludes approval wait time) |
| `sandbox` | boolean | Whether the command ran in a sandboxed environment |

### beforeReadFile fields

| Field | Type | Description |
|-------|------|-------------|
| `file_path` (input) | string | Absolute path to the file being read |
| `content` (input) | string | Full contents of the file |
| `attachments` (input) | array | Context attachments associated with the prompt. Each entry has a `type` (`"file"` or `"rule"`) and a `file_path`. |
| `permission` (output) | string | `"allow"` to proceed, `"deny"` to block |
| `user_message` (output) | string (optional) | Message shown to user when denied |

### beforeSubmitPrompt output

| Output Field | Type | Description |
|--------------|------|-------------|
| `continue` | boolean | Whether to allow the prompt submission to proceed |
| `user_message` | string (optional) | Message shown to the user when the prompt is blocked |

### afterAgentThought input

| Field | Type | Description |
|-------|------|-------------|
| `text` | string | Fully aggregated thinking text for the completed block |
| `duration_ms` | number (optional) | Duration in milliseconds for the thinking block |

### sessionStart fields

| Field | Type | Description |
|-------|------|-------------|
| `session_id` (input) | string | Unique identifier for this session (same as `conversation_id`) |
| `is_background_agent` (input) | boolean | Whether this is a background agent session vs interactive session |
| `composer_mode` (input) | string (optional) | The mode the composer is starting in (e.g., "agent", "ask", "edit") |
| `env` (output) | object (optional) | Environment variables to set for this session. Available to all subsequent hook executions |
| `additional_context` (output) | string (optional) | Additional context to add to the conversation's initial system context |

### sessionEnd input

| Field | Type | Description |
|-------|------|-------------|
| `session_id` | string | Unique identifier for the session that is ending |
| `reason` | string | How the session ended: "completed", "aborted", "error", "window\_close", or "user\_close" |
| `duration_ms` | number | Total duration of the session in milliseconds |
| `is_background_agent` | boolean | Whether this was a background agent session |
| `final_status` | string | Final status of the session |
| `error_message` | string (optional) | Error message if reason is "error" |

### preCompact fields

| Field | Type | Description |
|-------|------|-------------|
| `trigger` (input) | string | What triggered the compaction: "auto" or "manual" |
| `context_usage_percent` (input) | number | Current context window usage as a percentage (0-100) |
| `context_tokens` (input) | number | Current context window token count |
| `context_window_size` (input) | number | Maximum context window size in tokens |
| `message_count` (input) | number | Number of messages in the conversation |
| `messages_to_compact` (input) | number | Number of messages that will be summarized |
| `is_first_compaction` (input) | boolean | Whether this is the first compaction for this conversation |
| `user_message` (output) | string (optional) | Message to show to the user when compaction occurs |

### workspaceOpen output

| Output Field | Type | Description |
|--------------|------|-------------|
| `pluginPaths` | string\[] (optional) | Absolute paths to plugin directories to load for the current workspace. |

## Notes

- `preToolUse` is a generic hook that fires for all tool types (Shell, Read, Write, MCP, Task, etc.); use matchers to filter. `postToolUse` is called after successful tool execution; `postToolUseFailure` when a tool fails, times out, or is denied.
- `subagentStop` `followup_message` enables loop-style flows and is subject to the same loop limit as `stop` (default 5, configurable via `loop_limit`); `subagentStop` fires each time the subagent finishes, with `loop_count` increased by one on each follow-up.
- `beforeShellExecution` / `beforeMCPExecution`: invalid JSON or a response that doesn't match the schema blocks the action; crashes, timeouts, and non-zero exit codes other than `2` fail open by default (set `failClosed: true` to block; recommended for security-critical `beforeMCPExecution` hooks). Match on `mcp_server_name` (and `tool_name`) rather than `command`, which can differ between installs; a hook that allows anything it does not recognize should treat a missing or unexpected `mcp_server_name` as a deny.
- `beforeReadFile`: blocks sensitive files from being sent to the model; the same failure semantics apply to reads. `beforeTabFileRead` is triggered only by Tab (not Agent) and has no `attachments` field. `afterTabFileEdit` is triggered only by Tab and includes `range`, `old_line`, and `new_line`.
- `stop`: when `followup_message` is provided and non-empty, Grok Build automatically submits it as the next user message (loop-style flows). `loop_count` is how many times the stop hook has already triggered a follow-up (starts at 0); the default limit is 5 per script, configurable with `loop_limit` (`null` removes the cap).
- `sessionStart` runs fire-and-forget; the schema also accepts `continue` and `user_message`, but current callers do not enforce them and session creation is not blocked. `sessionEnd` is fire-and-forget; the response is logged but not used. `preCompact` is observational and cannot block or modify compaction.
- `workspaceOpen` fires once when Grok Build opens a workspace and again on every workspace folder change; skipped when the window has zero workspace folders; runs in the desktop app and the Grok Build TUI. It fires outside any agent session, so the request omits `conversation_id`, `generation_id`, `model`, `session_id`, and `transcript_path`.
- The JSON blocks above reproduce the source's pseudo-JSON (`|` alternatives and `//` comments) and are not valid JSON as written. The source text still contains Cursor names (`cursor_version`).
- Distinct from Claude Code hooks, OpenAI Codex hooks, and OpenCode plugin hooks; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/hooks (retrieved 2026-12-07)
- See also: Hooks (https://docs.grok.com/build/agents-window/hooks)

## Related

- [Hook examples](./hooks-examples.md)
