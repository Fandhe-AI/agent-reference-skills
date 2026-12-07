---
source: https://geminicli.com/docs/hooks/reference#lifecycle--system-hooks
---

# Lifecycle and system hooks

SessionStart, SessionEnd, Notification, and PreCompress hooks.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/hooks/writing-hooks

```javascript
#!/usr/bin/env node
// Initialize DB or resources
console.error('Initializing assistant...');

// Output to user
console.log(
  JSON.stringify({
    systemMessage: '🧠 Smart Assistant Loaded',
  }),
);
```

## Options / Props

| Event | Input fields | Relevant output fields | Behavior |
| --- | --- | --- | --- |
| `SessionStart` | `source` (`"startup" \| "resume" \| "clear"`) | `hookSpecificOutput.additionalContext` (`string`): Interactive: injected as the first turn in history; Non-interactive: prepended to the user's prompt. `systemMessage`: shown at the start of the session. | Fires on startup, resuming a session, or after `/clear`. Advisory only: `continue` and `decision` are ignored; startup is never blocked. |
| `SessionEnd` | `reason` (`"exit" \| "clear" \| "logout" \| "prompt_input_exit" \| "other"`) | `systemMessage`: displayed to the user during shutdown. | Fires when the CLI exits or a session is cleared. Best effort: the CLI will not wait for this hook and ignores all flow-control fields (`continue`, `decision`). |
| `Notification` | `notification_type` (`"ToolPermission"`), `message` (summary of the alert), `details` (JSON object with alert-specific metadata, e.g. tool name, file path) | `systemMessage`: displayed alongside the system alert. | Fires when the CLI emits a system alert (for example, Tool Permissions). Observability only: cannot block alerts or grant permissions automatically; flow-control fields are ignored. |
| `PreCompress` | `trigger` (`"auto" \| "manual"`) | `systemMessage`: displayed to the user before compression. | Fires before the CLI summarizes history to save tokens. Advisory only: fired asynchronously; cannot block or modify compression; flow-control fields are ignored. |

## Notes

- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-overview.md](./hooks-overview.md)
- [hooks-reference-schema.md](./hooks-reference-schema.md)
