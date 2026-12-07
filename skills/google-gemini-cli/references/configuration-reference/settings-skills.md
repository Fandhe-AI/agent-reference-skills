---
source: https://geminicli.com/docs/reference/configuration
---

# skills

The `skills` category toggles Agent Skills in Gemini CLI.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (settings key names, inline code).

```text
skills.enabled
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `skills.enabled` | boolean | `true` | Enable Agent Skills. Requires restart: Yes |
| `skills.disabled` | array | `[]` | List of disabled skills. Requires restart: Yes |

## Notes

- Gemini CLI Agent Skills are a separate feature from Claude Code Agent Skills (anthropic-claude-code-extend skill), OpenAI Codex skills (openai-codex skill) and OpenCode skills (opencode-usage skill); `skills.*` settings do not apply to them.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [admin](./settings-admin.md)
- [hooks](./settings-hooks.md)
