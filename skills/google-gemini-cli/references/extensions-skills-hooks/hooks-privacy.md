---
source: https://geminicli.com/docs/hooks/best-practices#privacy-considerations
---

# Hooks privacy considerations

Hook inputs and outputs may contain sensitive information; control telemetry and output suppression.

## Signature / Usage

Disable PII logging:

```json
{
  "telemetry": {
    "logPrompts": false
  }
}
```

## Notes

- What data is collected: hook telemetry may include inputs (prompts, code) and outputs (decisions, reasons) unless disabled.
- Suppress output: individual hooks can request their metadata be hidden from logs and telemetry by returning `"suppressOutput": true` in their JSON response. `suppressOutput` only affects background logging; any `systemMessage` or `reason` in the JSON is still displayed to the user in the terminal.
- Sensitive data in hooks: minimize logging (don't write sensitive data to log files); sanitize outputs (remove sensitive data before outputting JSON or writing to stderr).
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-security.md](./hooks-security.md)
- [hooks-debugging.md](./hooks-debugging.md)
