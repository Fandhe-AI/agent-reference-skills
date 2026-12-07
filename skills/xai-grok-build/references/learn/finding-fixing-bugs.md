---
source: https://docs.grok.com/build/agents-window/learn/finding-fixing-bugs
---

# Finding and fixing bugs

Debugging fundamentals, quick fixes versus Debug Mode, running multiple models in parallel, and feeding runtime evidence to the agent.

## Signature / Usage

Runtime evidence for a slow Postgres query:

```text
EXPLAIN ANALYZE
```

## Notes

- Fundamentals: reliable reproduction, minimal case, isolate variables, specific hypotheses, instrument code, prevent regressions with tests.
- Simple errors: paste the error and context. Trickier bugs: Debug Mode generates hypotheses, instruments code, asks you to reproduce, analyzes logs, then makes a targeted fix.
- Run the same debugging prompt across multiple models from the agent dropdown; each agent works in isolation; Grok Build suggests which solution it believes is best, and you should evaluate the reasoning.
- Evidence sources: direct questions, pasted terminal output or logs, the integrated browser for frontend issues, and MCP servers (the source lists Sentry, Datadog, databases, Linear or GitHub Issues).
- Common failure pattern: accepting fixes you do not understand.
- The `Agent example` bodies for stack-trace and `EXPLAIN ANALYZE` debugging are empty in the retrieved source text.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; Debug Mode and MCP here are Grok Build features.
- Source: https://docs.grok.com/build/agents-window/learn/finding-fixing-bugs (retrieved 2026-12-07)

## Related

- [Reviewing and testing code](./reviewing-testing.md)
- [Debugging guide](../guides/debugging.md)
