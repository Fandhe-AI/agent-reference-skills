---
source: https://geminicli.com/docs/cli/tutorials/task-planning
---

# Plan tasks with todos

Ask Gemini CLI for a plan, review and iterate on the todo list generated with the `write_todos` tool, execute step by step, and monitor progress with Ctrl+T.

## Signature / Usage

Ask for a plan:

```text
I want to migrate this project from JavaScript to TypeScript. Please make a plan first.
```

Execute the plan:

```text
Looks good. Start with the first step.
```

Adjust the plan:

```text
Actually, let's skip the 'server.js' refactor for now. It's too risky.
```

## Notes

- Prerequisites: Gemini CLI installed and authenticated; a complex task in mind (for example, a multi-file refactor or new feature).
- Benefits: visibility (see the plan before it starts), focus (the agent knows the current step), resilience (the plan helps when the agent gets stuck).
- Gemini analyzes the codebase and uses the `write_todos` tool to generate a structured list. Example plan: 1. Create `tsconfig.json`. 2. Rename `.js` files to `.ts`. 3. Fix type errors in `utils.js`. 4. Fix type errors in `server.js`. 5. Verify build passes.
- Review the plan and tell the agent about missing steps ("You forgot to add a step for installing `@types/node`.") or wrong order ("Let's verify the build _after_ each file, not just at the end."); the agent updates the todo list dynamically.
- While running, the todo list updates in real time above the input box; the active task is highlighted (for example `[IN_PROGRESS] Create tsconfig.json`) and completed tasks are marked done.
- Press **Ctrl+T** to toggle the full todo list (pending, in-progress, completed), which may otherwise be hidden to save space.
- When plans change, the agent marks a task as `cancelled` or removes it and moves on.
- This is Gemini CLI's todo list, not Plan Mode (see plan-mode-steering.md) and distinct from Claude Code todos / plan mode (anthropic-claude-code).
- Source: https://geminicli.com/docs/cli/tutorials/task-planning (v0.72.1)

## Related

- [plan-mode-steering.md](./plan-mode-steering.md)
- [session-management-tutorial.md](./session-management-tutorial.md)
- [memory-management.md](./memory-management.md)
