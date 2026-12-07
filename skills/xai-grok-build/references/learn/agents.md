---
source: https://docs.grok.com/build/agents-window/learn/agents
---

# Agents

An agent is tools in a loop: give it a goal and it decides the steps through successive tool calls.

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

- Example: "add a dark mode toggle to my settings page" leads the agent to search the codebase, read files, plan, implement, run tests, and fix errors.
- Your role shifts to task manager: multiple agents can work on different parts of a codebase in parallel.
- Agents suit tasks with clear objectives and established patterns (tests, docs, consistent refactors, bugs with clear errors). They struggle with deep system-interaction debugging, pixel-perfect mockups, and libraries absent from training data.
- Treat agents like fast junior developers: they can loop on failing approaches, use more tokens than simple questions, and may make unintended changes without constraints. You remain responsible for verification.
- Start with small, well-defined tasks; delegate larger chunks with checkpoints.
- Distinct from Claude Code, OpenAI Codex, and OpenCode agents; this page is a general course chapter using Grok Build.
- Source: https://docs.grok.com/build/agents-window/learn/agents (retrieved 2026-12-07)

## Related

- [Tool calling](./tool-calling.md)
- [Working with agents](./working-with-agents.md)
