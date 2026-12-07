---
source: https://geminicli.com/docs/hooks/reference
---

# Hooks reference: schemas and common fields

Technical specification for hook definitions, base input, and common output fields.

## Signature / Usage

Base input schema (all hooks receive these via `stdin`):

```typescript
{
  "session_id": string,      // Unique ID for the current session
  "transcript_path": string, // Absolute path to session transcript JSON
  "cwd": string,             // Current working directory
  "hook_event_name": string, // The firing event (for example "BeforeTool")
  "timestamp": string        // ISO 8601 execution time
}
```

## Options / Props

Hook definition:

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `matcher` | `string` | No | A regex (for tools) or exact string (for lifecycle) to filter when the hook runs. |
| `sequential` | `boolean` | No | If `true`, hooks in this group run one after another. If `false`, they run in parallel. |
| `hooks` | `array` | Yes | An array of hook configurations. |

Hook configuration:

| Field | Type | Required | Description |
| --- | --- | --- | --- |
| `type` | `string` | Yes | The execution engine. Currently only `"command"` is supported. |
| `command` | `string` | Yes\* | The shell command to execute. (Required when `type` is `"command"`). |
| `name` | `string` | No | A friendly name for identifying the hook in logs and CLI commands. |
| `timeout` | `number` | No | Execution timeout in milliseconds (default: 60000). |
| `description` | `string` | No | A brief explanation of the hook's purpose. |

Common output fields (in `stdout` JSON):

| Field | Type | Description |
| --- | --- | --- |
| `systemMessage` | `string` | Displayed immediately to the user in the terminal. |
| `suppressOutput` | `boolean` | If `true`, hides internal hook metadata from logs/telemetry. |
| `continue` | `boolean` | If `false`, stops the entire agent loop immediately. |
| `stopReason` | `string` | Displayed to the user when `continue` is `false`. |
| `decision` | `string` | `"allow"` or `"deny"` (alias `"block"`). Specific impact depends on the event. |
| `reason` | `string` | The feedback/error message provided when a `decision` is `"deny"`. |

## Notes

- Global mechanics: `stdin` for input (JSON), `stdout` for output (JSON), `stderr` for logs and feedback. Exit `0`: success, `stdout` parsed as JSON (preferred for all logic). Exit `2`: system block, action blocked, `stderr` used as the rejection reason. Other: warning, non-fatal, the CLI continues with a warning. The script must not print any plain text to `stdout` other than the final JSON.
- Hooks are defined in `settings.json` within the `hooks` object. Each event (for example, `BeforeTool`) contains an array of hook definitions.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-tool-events.md](./hooks-tool-events.md)
- [hooks-agent-events.md](./hooks-agent-events.md)
- [hooks-model-events.md](./hooks-model-events.md)
- [hooks-lifecycle-events.md](./hooks-lifecycle-events.md)
- [hooks-stable-model-api.md](./hooks-stable-model-api.md)
