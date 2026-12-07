---
source: https://docs.grok.com/build/agents-window/learn/context
---

# Context

Working with AI models is about managing the context you provide: system prompt, user messages, attachments, and the growing conversation.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/learn/tool-calling

```json
{
  "tool": "read_file",
  "parameters": {
    "filepath": "src/components/Button.tsx"
  }
}
```

## Notes

- Context is a working-memory list: a system prompt from the tool creator, then user messages, then model outputs. Images can be attached and read.
- Tools like Grok Build can add open files, terminal output, linter errors, and more automatically.
- Context grows with every turn; each model has a context limit, so tools show usage and offer compression or summarization.
- Tool calling lets the model retrieve context itself.
- Source: https://docs.grok.com/build/agents-window/learn/context (retrieved 2026-12-07)

## Related

- [Tool calling](./tool-calling.md)
- [Working with agents](./working-with-agents.md)
