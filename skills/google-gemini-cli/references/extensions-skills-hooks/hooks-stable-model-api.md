---
source: https://geminicli.com/docs/hooks/reference#stable-model-api
---

# Stable Model API (LLMRequest / LLMResponse)

Structures Gemini CLI uses so hooks don't break across SDK updates.

## Signature / Usage

**LLMRequest**:

```typescript
{
  "model": string,
  "messages": Array<{
    "role": "user" | "model" | "system",
    "content": string // Non-text parts are filtered out for hooks
  }>,
  "config": { "temperature": number, ... },
  "toolConfig": { "mode": string, "allowedFunctionNames": string[] }
}

```

**LLMResponse**:

```typescript
{
  "candidates": Array<{
    "content": { "role": "model", "parts": string[] },
    "finishReason": string
  }>,
  "usageMetadata": { "totalTokenCount": number }
}
```

## Notes

- Used by `BeforeModel`, `BeforeToolSelection`, and `AfterModel` hooks. Non-text parts are filtered out for hooks.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-model-events.md](./hooks-model-events.md)
