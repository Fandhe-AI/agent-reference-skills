---
source: https://geminicli.com/docs/reference/configuration
---

# hooksConfig and hooks

`hooksConfig` is the canonical toggle for the hooks system; `hooks` lists the hook arrays per event.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/reference/configuration (settings key names, inline code).

```text
hooks.BeforeTool
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `hooksConfig.enabled` | boolean | `true` | Canonical toggle for the hooks system. When disabled, no hooks will be executed. Requires restart: Yes |
| `hooksConfig.disabled` | array | `[]` | List of hook names (commands) that should be disabled. Hooks in this list will not execute even if configured. |
| `hooksConfig.notifications` | boolean | `true` | Show visual indicators when hooks are executing. |
| `hooks.BeforeTool` | array | `[]` | Hooks that execute before tool execution. Can intercept, validate, or modify tool calls. |
| `hooks.AfterTool` | array | `[]` | Hooks that execute after tool execution. Can process results, log outputs, or trigger follow-up actions. |
| `hooks.BeforeAgent` | array | `[]` | Hooks that execute before agent loop starts. Can set up context or initialize resources. |
| `hooks.AfterAgent` | array | `[]` | Hooks that execute after agent loop completes. Can perform cleanup or summarize results. |
| `hooks.Notification` | array | `[]` | Hooks that execute on notification events (errors, warnings, info). Can log or alert on specific conditions. |
| `hooks.SessionStart` | array | `[]` | Hooks that execute when a session starts. Can initialize session-specific resources or state. |
| `hooks.SessionEnd` | array | `[]` | Hooks that execute when a session ends. Can perform cleanup or persist session data. |
| `hooks.PreCompress` | array | `[]` | Hooks that execute before chat history compression. Can back up or analyze conversation before compression. |
| `hooks.BeforeModel` | array | `[]` | Hooks that execute before LLM requests. Can modify prompts, inject context, or control model parameters. |
| `hooks.AfterModel` | array | `[]` | Hooks that execute after LLM responses. Can process outputs, extract information, or log interactions. |
| `hooks.BeforeToolSelection` | array | `[]` | Hooks that execute before tool selection. Can filter or prioritize available tools dynamically. |

## Notes

- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend skill), OpenAI Codex hooks (openai-codex skill) and OpenCode plugin hooks (opencode-build skill); event names and configuration shapes differ.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)

## Related

- [skills](https://geminicli.com/docs/reference/configuration)
- [tools](https://geminicli.com/docs/reference/configuration)
