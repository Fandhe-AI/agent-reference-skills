---
source: https://dev.meta.ai/docs/muse-code/agents
---

# Agents

Pass custom subagent definitions with `--agents` and raise the agent execution capacity.

## Signature / Usage

### Define a subagent (`agents.json`)

```json
{
  "subagent": {
    "description": "Executes one well-defined coding part of a larger plan, such as implementing a module, adding tests or fixing a bug.",
    "prompt": "You receive one part of a larger plan from the lead. Complete that part as the task describes, creating or changing the files it needs. Run the checks the task names. Reply with what you changed and whether the checks pass.",
    "model": "muse-ember-1.1",
    "effort": "medium"
  }
}
```

### Start an interactive session with the definitions

```bash
muse --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)"
```

### Run headless with the definitions

```bash
muse exec --model muse-wonder-1.0 --reasoning-effort high --agents "$(cat agents.json)" \
  "Plan the work in PLAN.md, hand each well-defined part to a subagent, and check every result."
```

### Resume a session with the definitions

```bash
muse resume --last --agents "$(cat agents.json)"
```

### Raise the agent limit for a run

`-c agents.execution_capacity=17`

Runs the lead and up to 16 subagents at once (range 1 to 64; default 8, or 64 when the lead runs at `max` or `ultra` effort).

### Keep a definition in a file

```markdown
---
name: subagent
description: Executes one well-defined coding part of a larger plan, such as implementing a module, adding tests or fixing a bug.
model: muse-ember-1.1
effort: medium
---

You receive one part of a larger plan from the lead. Complete that part as the task
describes, creating or changing the files it needs. Run the checks the task names.
Reply with what you changed and whether the checks pass.
```

Save it under `.agents/agents/` (project) or `~/.config/muse/agents/` (user).

## Notes

- `--agents` may appear once per command and is not saved; every `muse exec` run needs it.
- Agent names use lowercase letters and single hyphens. Check model IDs against `/models`; an unavailable model falls back to the lead's model by default.
- A definition can narrow the lead's toolset but not expand it.
- These subagents are Muse Code's own and differ from Claude Code subagents, OpenAI Codex subagents and OpenCode agents.
- Source: https://dev.meta.ai/docs/muse-code/agents (retrieved 2026-12-24)

## Related

- [workflows.md](./workflows.md)
- [../references/extending/agent-definitions.md](../references/extending/agent-definitions.md)
