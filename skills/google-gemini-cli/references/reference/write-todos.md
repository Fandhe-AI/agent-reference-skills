---
source: https://geminicli.com/docs/tools/todos
---

# Todo tool (`write_todos`)

The `write_todos` tool allows the Gemini agent to maintain an internal list of subtasks for multi-step requests.

## Signature / Usage

Ask for a plan to trigger the tool. Snippet taken from https://geminicli.com/docs/cli/tutorials/task-planning (the "How to ask for a plan" prompt; Gemini uses `write_todos` to generate a structured list). Press **Ctrl+T** to toggle the full list view.

```text
I want to migrate this project from JavaScript to TypeScript. Please make a plan first.
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `todos` | array of objects, required | The complete list of tasks. |
| `todos[].description` | string | Technical description of the task. |
| `todos[].status` | enum | `pending`, `in_progress`, `completed`, `cancelled`, or `blocked`. |

## Notes

- The agent uses this tool to manage its execution plan and provide progress updates to the CLI interface.
- **Interface:** Updates the progress indicator above the CLI input prompt.
- **Exclusivity:** Only one task can be marked `in_progress` at any time.
- **Persistence:** Todo state is scoped to the current session.
- **Interaction:** Users can toggle the full list view using **Ctrl+T**.
- Use cases: breaking down a complex feature implementation into manageable steps; coordinating multi-file refactoring tasks; providing visibility into the agent's current focus during long-running tasks.
- Gemini CLI's `write_todos` is distinct from the todo tools of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/todos (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/cli/tutorials/task-planning (v0.72.1, retrieved 2026-12-07)

## Related

- [tracker-tools.md](./tracker-tools.md)
- [tools-reference.md](./tools-reference.md)
