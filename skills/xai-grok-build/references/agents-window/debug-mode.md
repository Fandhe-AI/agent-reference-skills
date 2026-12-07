---
source: https://docs.grok.com/build/agents-window/agent/debug-mode
---

# Debug mode

Debug Mode helps find root causes of tricky bugs. Instead of immediately writing code, the agent generates hypotheses, adds log statements, and uses runtime information to pinpoint the issue before making a targeted fix.

## Signature / Usage

Switch to Debug Mode with the mode picker dropdown in Agent, or press the shortcut for quick switching:

```text
Shift+Tab
```

## Options / Props

### How it works

| Step | Description |
| --- | --- |
| 1. Explore and hypothesize | The agent explores relevant files, builds context, and generates multiple hypotheses about potential root causes. |
| 2. Add instrumentation | The agent adds log statements that send data to a local debug server running in a Grok Build extension. |
| 3. Reproduce the bug | Debug Mode asks you to reproduce the bug and provides specific steps. |
| 4. Analyze logs | The agent reviews the collected logs to identify the actual root cause based on runtime evidence. |
| 5. Make targeted fix | The agent makes a focused fix that directly addresses the root cause, often only a few lines of code. |
| 6. Verify and clean up | You can re-run the reproduction steps to verify the fix. Once confirmed, the agent removes all instrumentation. |

## Notes

- Best for: bugs you can reproduce but can't figure out; race conditions and timing issues; performance problems and memory leaks; regressions where something used to work.
- Tips: provide detailed context (error messages, stack traces, specific steps); follow reproduction steps exactly; reproduce multiple times if needed; be specific about expected vs. actual behavior.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/debug-mode (retrieved 2026-12-07)
- See also: Plan mode (https://docs.grok.com/build/agents-window/agent/plan-mode)

## Related

- [Agent overview](./agent-overview.md)
