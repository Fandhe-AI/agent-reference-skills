---
source: https://dev.meta.ai/docs/muse-code/agents
---

# Replace the default subagent

When the lead spawns a subagent without naming one of your agents, Muse Code uses its built-in `general-purpose` subagent. A definition you pass with `--agents` takes the place of the built-in subagent with the same name for that run.

## Signature / Usage

The built-in `general-purpose`, written as an agent definition:

```json
{
  "general-purpose": {
    "description": "General-purpose agent for complex, multi-step tasks that require exploration and action.",
    "prompt": "Complete the delegated task using only the effective capabilities supplied for this agent. Return a concise result to the parent."
  }
}
```

This file keeps the built-in instructions and adds a model and effort, also replacing `workflow-subagent`:

```json
{
  "subagent": {
    "description": "Executes one well-defined coding part of a larger plan, such as implementing a module, adding tests or fixing a bug.",
    "prompt": "You receive one part of a larger plan from the lead. Complete that part as the task describes, creating or changing the files it needs. Run the checks the task names. Reply with what you changed and whether the checks pass.",
    "model": "muse-ember-1.1",
    "effort": "medium"
  },
  "general-purpose": {
    "description": "General-purpose agent for complex, multi-step tasks that require exploration and action.",
    "prompt": "Complete the delegated task using only the effective capabilities supplied for this agent. Return a concise result to the parent.",
    "model": "muse-ember-1.1",
    "effort": "medium"
  },
  "workflow-subagent": {
    "description": "Workflow child agent for one delegated Workflow task.",
    "prompt": "Complete the delegated Workflow task using only the effective capabilities supplied for this agent. Return a concise result to the Workflow owner.",
    "model": "muse-ember-1.1",
    "effort": "medium"
  }
}
```

Pass it the same way:

```bash
muse --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)"
```

## Notes

- The built-in sets no `model` or `effort`, so it runs on the lead's model at the lead's effort: a part meant for a Muse Ember subagent runs on Muse Wonder instead and costs more. It sets no `tools` either, so it gets every tool the lead has.
- [Workflow](https://dev.meta.ai/docs/muse-code/workflows) children use the built-in `workflow-subagent` the same way, unless the workflow sets a model or effort for that child, which overrides any definition.
- By default, Muse Code runs up to eight agents at once, counting the lead, or 64 when the lead runs at `max` or `ultra` effort. To run more subagents in parallel, raise `agents.execution_capacity` for the run, from 1 to 64; for example, `-c agents.execution_capacity=17` runs the lead and up to 16 subagents at once.
- Source inconsistency: this page gives the 64-agent default to a lead at `max` or `ultra` effort, and changelog 1.4.0 says the same for `max`; https://dev.meta.ai/docs/muse-code/extending#multi-agent mentions only an unconfigured `ultra` root.
- Muse Code's built-in subagents are unrelated to those of Claude Code, OpenAI Codex and OpenCode.
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [agent-definitions.md](./agent-definitions.md)
- [subagents.md](./subagents.md)
