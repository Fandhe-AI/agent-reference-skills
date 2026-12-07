---
source: https://docs.grok.com/build/agents-window/learn/understanding-your-codebase
---

# Understanding your codebase

Agentic search (grep, ripgrep, Instant Grep), semantic search, how to phrase questions, the Explore subagent, and architectural diagrams.

## Signature / Usage

A targeted search the agent may run for the prompt "Find all files that import from our PaymentService":

```text
import.*PaymentService
```

## Notes

- Agents use `grep` for exact strings and `ripgrep` for recursive search; the source says Grok Build adds Instant Grep (beta) to speed up searches on large codebases. No configuration is needed.
- Agent can also search by meaning and combine it with grep.
- Phrase questions from specific (exact function name) to broad ("help me understand what happens when a user submits a payment").
- Built-in Explore subagent: runs in its own context window with a faster model and returns only findings.
- Mermaid diagrams can reveal architectural issues.
- Common failure pattern: changing before understanding; ask the agent to explore first.
- Distinct from Claude Code, OpenAI Codex, and OpenCode subagents; the Explore subagent here is a Grok Build feature.
- Source: https://docs.grok.com/build/agents-window/learn/understanding-your-codebase (retrieved 2026-12-07)

## Related

- [Developing features](./creating-features.md)
- [Understanding unfamiliar code](../guides/code-understanding.md)
