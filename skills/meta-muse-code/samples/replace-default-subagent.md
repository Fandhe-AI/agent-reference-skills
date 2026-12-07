---
source: https://dev.meta.ai/docs/muse-code/agents#replace-the-default-subagent
---

# Replace the default subagent

Override the built-in `general-purpose` and `workflow-subagent` so every child runs on a lower-cost model.

## Signature / Usage

The built-in `general-purpose` subagent, written as an agent definition:

```json
{
  "general-purpose": {
    "description": "General-purpose agent for complex, multi-step tasks that require exploration and action.",
    "prompt": "Complete the delegated task using only the effective capabilities supplied for this agent. Return a concise result to the parent."
  }
}
```

`agents.json` that keeps the built-in instructions and adds a model and effort:

```json
{
  "subagent": {
    "description": "Executes one well-defined coding part of a larger plan, such as implementing a module, adding tests or fixing a bug.",
    "prompt": "You receive one part of a larger plan from the lead. Complete that part as the task describes, creating or changing the files it needs. Run the checks the task names. Reply with what you changed and whether the checks pass.",
    "model": "muse-ember-1.0",
    "effort": "medium"
  },
  "general-purpose": {
    "description": "General-purpose agent for complex, multi-step tasks that require exploration and action.",
    "prompt": "Complete the delegated task using only the effective capabilities supplied for this agent. Return a concise result to the parent.",
    "model": "muse-ember-1.0",
    "effort": "medium"
  },
  "workflow-subagent": {
    "description": "Workflow child agent for one delegated Workflow task.",
    "prompt": "Complete the delegated Workflow task using only the effective capabilities supplied for this agent. Return a concise result to the Workflow owner.",
    "model": "muse-ember-1.0",
    "effort": "medium"
  }
}
```

```bash
muse --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)"
```

## Notes

- Without a `model` or `effort`, the built-in subagent runs on the lead's model at the lead's effort, which costs more when the lead is the larger model.
- A definition passed with `--agents` replaces the built-in of the same name for that run. When names collide, the first wins in this order: organization-managed, `--agents`, project files, user files, plugins, built-ins. A managed definition cannot be replaced.
- A workflow that sets a model or effort for a child overrides any definition.
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-07)

## Related

- [Replace the default subagent reference](../references/extending/replace-default-subagent.md)
- [Custom agents with --agents](./custom-agents-json.md)
