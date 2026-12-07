---
source: https://antigravity.google/docs/dynamic-workflows
---

# Dynamic Workflows: script building blocks

You don't need to write Python to use Dynamic Workflows, but knowing the building blocks helps you review what a workflow will do and ask for specific options in your prompt.

## Signature / Usage

The kind of script the agent writes for a parallel review prompt:

```python
phase("Discover")
files = await agent(
    "List the Python files changed since main. Paths only.",
    schema={"type": "array", "items": {"type": "string"}},
)

phase("Review")
# parallel() runs one agent per file at the same time.
# role titles each agent's card.
reviews = await parallel(
    files,
    lambda f: agent(
        f"Review {f} for unhandled exceptions. Reply with a one-line verdict.",
        schema={"type": "string"},
        role=f"Review {f}",
        model="flash",
    ),
)
for r in reviews:
    log(r)
```

Re-run a saved script with a prompt such as:

```text
/run-workflow Run scripts/review-changes.py
```

## Options / Props

| Building block | What it does |
| --- | --- |
| `phase(name)` | Starts a named phase. Later logs, tool calls, and agent cards are grouped under it. |
| `log(*args)` | Adds a line to the current phase in the workflow step and to the result that the main agent receives. |
| `agent(prompt, schema, role, type_name, workspace, model)` | Defines an agent. `await agent(prompt, schema)` runs it once and returns its result. `a = agent(...)` followed by `await a(prompt, schema)` runs one turn of a conversation that lasts across calls. |
| `parallel(items, fn)` | Runs `fn(item)` for every item at the same time and returns the results in item order. If one item fails, the others are canceled. |
| `pipeline(items, fn)` | Runs `fn(item)` for one item at a time and returns the results in item order. |
| `await trajectory(...)` | Returns earlier steps of the current conversation (before the workflow started), optionally filtered by step type, tool name, index range, or the last N steps. |
| `args` | A dictionary of optional arguments that the agent passes to the script (empty when there are none). |
| `CONVERSATION_ID`, `STEP_INDEX`, `WORKSPACES` | The conversation ID, the index of the workflow step, and your workspace folders (primary first). The script runs in your primary workspace folder. |

Agent customization (ask for these in your `/run-workflow` prompt):

| Parameter | Values |
| --- | --- |
| Model (`model`) | By default workflow agents use your conversation's model (`inherit`). Ask for a lighter tier, such as `flash_lite` or `flash`, for fast, high-volume checks, or `pro` for deeper reasoning. An agent fails with the list of valid choices if a tier isn't available to you. |
| Agent type (`type_name`) | `self` (the default) uses the current agent's configuration and tools. You can also use the built-in `research` agent for read-only codebase research, or the name of one of your custom subagents. |
| Workspace (`workspace`) | `inherit` (the default) uses your current workspace. `branch` gives each agent its own isolated Git worktree, useful when agents edit code in parallel. `share` gives each agent a new working copy that shares the underlying repository storage. |

## Notes

- Available on: Antigravity App, Antigravity CLI.
- The `schema` of an agent is a JSON Schema for its result. The agent returns its result through a `finish` tool that checks it against the schema, and the script receives the parsed value. Use `{"type": "string"}` for a free-form answer.
- Re-running: ask the agent to save the script to a `.py` file in your workspace, then run it again. Antigravity asks you to approve the script each time it runs, unless you've chosen to always allow it.
- These scripts are Antigravity Dynamic Workflows, not Claude Code, OpenAI Codex (openai-codex), or OpenCode (opencode-usage) workflows or hooks.
- Source: https://antigravity.google/docs/dynamic-workflows (retrieved 2026-12-07)

## Related

- [dynamic-workflows.md](./dynamic-workflows.md)
- [swarm.md](./swarm.md)
- Antigravity docs (plain text, other scopes): Custom subagents (https://antigravity.google/docs/subagents#custom-subagents)
