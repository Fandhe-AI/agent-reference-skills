---
source: https://docs.grok.com/build/agents-window/learn/working-with-agents
---

# Working with agents

The agent harness (instructions, tools, model), writing effective prompts, managing context, and avoiding scope creep.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/learn/customizing-agents

```text
- Tests use Vitest, not Jest. See `src/__tests__/example.test.ts` for patterns.
- Style with Tailwind utility classes. No CSS modules or styled-components.
- API routes go in `app/api/[resource]/route.ts` following existing patterns.
```

## Notes

- The harness has three parts: instructions (system prompt and rules), tools (file editing, codebase search, terminal), and the model you pick. Different harnesses and models behave differently.
- Prompts: a vague prompt ("Add a user settings page") forces guesses; a constrained prompt references existing files, components, and scope. The source's constrained-prompt example body is empty in the retrieved text.
- Context: start a new conversation for a new task or when the agent makes mistakes; reference a past chat to carry context (the source example uses `@Red auth refactor`).
- Scope creep: if the agent makes unrelated changes, stop and break the task into smaller pieces.
- Distinct from Claude Code, OpenAI Codex, and OpenCode harnesses; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/learn/working-with-agents (retrieved 2026-12-07)

## Related

- [Understanding your codebase](./understanding-your-codebase.md)
- [Context](./context.md)
