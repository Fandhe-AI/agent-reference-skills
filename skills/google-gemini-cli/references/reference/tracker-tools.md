---
source: https://geminicli.com/docs/tools/tracker
---

# Tracker tools (`tracker_*`)

Experimental feature currently under active development. The `tracker_*` tools allow the Gemini agent to maintain an internal, persistent graph of tasks and dependencies for multi-step requests; a more robust and granular alternative to the legacy `write_todos` tool.

## Signature / Usage

The agent calls these tools itself for multi-step requests; the source points to the Task planning tutorial for usage. That tutorial starts by asking for a plan; snippet taken from https://geminicli.com/docs/cli/tutorials/task-planning (How to ask for a plan):

```text
I want to migrate this project from JavaScript to TypeScript. Please make a plan first.
```

Task state is stored in the `.gemini/tmp/tracker/<session-id>` directory.

## Options / Props

| Tool | Description |
| --- | --- |
| `tracker_create_task` | Creates a new task in the tracker. You can specify a title, description, and task type (`epic`, `task`, `bug`). |
| `tracker_update_task` | Updates an existing task's status (`open`, `in_progress`, `blocked`, `closed`), description, or dependencies. |
| `tracker_get_task` | Retrieves the full details of a specific task by its 6-character hex ID. |
| `tracker_list_tasks` | Lists tasks in the tracker, optionally filtered by status, type, or parent ID. |
| `tracker_add_dependency` | Adds a dependency between two tasks, ensuring topological execution. |
| `tracker_visualize` | Renders an ASCII tree visualization of the current task graph. |

## Notes

- Enable via `experimental.taskTracker`.
- **Interface:** Updates the progress indicator and task tree above the CLI input prompt.
- **Persistence:** Task state is saved automatically to the `.gemini/tmp/tracker/<session-id>` directory. Task states are session-specific and do not persist across different sessions.
- **Dependencies:** Tasks can depend on other tasks, forming a directed acyclic graph (DAG). The agent must resolve dependencies before starting blocked tasks.
- **Interaction:** Users can view the current state of the tracker by asking the agent to visualize it, or by running `gemini-cli` commands if implemented.
- Use cases: coordinating multi-file refactoring projects; breaking down a mission into a hierarchy of epics and tasks; tracking bugs and feature requests within an active codebase; providing visibility into the agent's current focus and remaining work.
- See the Task planning tutorial for usage details and migration from the legacy todo list. The tutorial's walkthrough itself shows the legacy `write_todos` list; the source has no tracker-specific prompt example.
- Gemini CLI's tracker is distinct from task tools of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/tools/tracker (v0.72.1, retrieved 2026-12-07)

## Related

- [write-todos.md](./write-todos.md)
- [tools-reference.md](./tools-reference.md)
- [tool-argument-keys.md](./tool-argument-keys.md)
